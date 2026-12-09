"""Three reading sets written for the Rohtak mocks.

The Rohtak builder used to borrow the Indore builders' sets. That worked until
both papers were built in one run: the audit then found eighteen questions
appearing in two papers, because "reuse the passage" had quietly become "reuse
the question". A passage may be shared; a published question may not. These
three passages belong to the Rohtak shelf alone.

Each set is one passage of about 450 words with six questions, matching what
the paper prints: one set, questions on the argument rather than on trivia.
"""

PASSAGE_1 = """A town that has decided to pedestrianise its market square always
discovers, a few months in, that it has not solved a traffic problem so much as
moved one. The cars that used to park outside the shops now circle the streets
behind them, and the shopkeepers on those streets report the thing the
pedestrianisation was meant to end: congestion. This is usually reported as a
failure. It is better understood as the predictable result of measuring success
at the wrong boundary. The square did not become emptier because drivers
vanished; it became emptier because the cost of stopping there rose, and drivers
who still wanted to stop went looking for somewhere cheaper. A council that
counts only the square will always be able to claim a triumph. A council that
counts the whole town will sometimes find it has simply redistributed harm to
people with less power to object.

None of this argues against pedestrianisation. It argues against drawing the
boundary at the edge of the thing you want to improve. The same error appears
wherever a policy is judged by the state of the place the policy was aimed at.
A school that raises its own results by declining difficult applicants has not
raised anything except its own results. A hospital that shortens waiting times
by sending patients to a different hospital has shortened its own waiting times.
In each case the measurement is accurate and the conclusion drawn from it is
false, because the accounting stops where the effect does not.

The awkward implication is that the honest measure is usually the harder one to
collect. It requires following people and effects out of the jurisdiction of the
body being judged, which is exactly what that body has least incentive to do.
Some councils do it anyway, and their reports read strangely to anyone used to
the ordinary genre, because they contain sentences that begin "we do not yet
know". A report that admits it has not finished counting is not weaker evidence
than one that has stopped counting early; it is often the only honest kind.

There is a further complication. Displacement is not always bad. A town that
pushes heavy vehicles off a street where children cross and onto a bypass is
displacing harm, and doing it deliberately. The difference between a good
redistribution and a bad one is not whether the harm moved but who it moved
towards. When the harm moves to people who can complain, bargain and vote, it
tends to move again, which is roughly what a functioning politics is for. When
it moves to people who cannot, it stays where it lands and quietly becomes part
of the background. That is why the question a council should ask about any
improvement is not "has the problem gone" but "who has it now".
"""

SET_1 = [
    {
        "prompt": "The author treats the shopkeepers' reports of congestion as",
        "options": [
            "evidence that pedestrianisation does not work.",
            "a predictable consequence of where the improvement was measured.",
            "proof that drivers ignore the new restrictions.",
            "an exaggeration produced by commercial self-interest.",
        ],
        "answer": 1,
        "explanation": "The second paragraph opens 'None of this argues against "
                       "pedestrianisation', and the first says the outcome is "
                       "'better understood as the predictable result of "
                       "measuring success at the wrong boundary'. The reports are "
                       "expected, not discrediting.",
        "trap": "Option 1 is the reading the passage explicitly sets up and then "
                "refuses: 'This is usually reported as a failure. It is better "
                "understood as...'.",
        "shortcut": "'Better understood as' signals that the preceding view is "
                    "the common one and the following clause is the author's.",
    },
    {
        "prompt": "The school and hospital examples are used to show that",
        "options": [
            "public institutions routinely falsify their figures.",
            "accurate measurement can support a false conclusion when the accounting stops too early.",
            "competition between institutions lowers standards.",
            "difficult applicants and sick patients are alike in being hard to count.",
        ],
        "answer": 1,
        "explanation": "The paragraph concludes: 'the measurement is accurate and "
                       "the conclusion drawn from it is false, because the "
                       "accounting stops where the effect does not.' Nothing is "
                       "said about falsification.",
        "trap": "Option 1 is tempting because both examples look like cheating, "
                "but the author insists the numbers themselves are accurate.",
        "shortcut": "When an example is followed by a general sentence, the general "
                    "sentence names what the example is for.",
    },
    {
        "prompt": "According to the passage, the honest measure is hard to collect because",
        "options": [
            "the data required are not collected by any agency.",
            "it must follow effects beyond the area of the body being judged.",
            "councils lack the staff to conduct long studies.",
            "residents refuse to answer surveys about displacement.",
        ],
        "answer": 1,
        "explanation": "The third paragraph says it 'requires following people and "
                       "effects out of the jurisdiction of the body being judged, "
                       "which is exactly what that body has least incentive to "
                       "do'.",
        "trap": "Option 1 sounds like the same thing but the barrier the passage "
                "names is incentive and jurisdiction, not the existence of data.",
        "shortcut": "Locate the causal word: 'because' points straight at the "
                    "clause that answers a why-question.",
    },
    {
        "prompt": "The phrase 'displacing harm' in the fourth paragraph is used to suggest that",
        "options": [
            "moving a problem can be justified by where it is moved to.",
            "all redistribution of harm is equally objectionable.",
            "harm can be eliminated if it is moved far enough away.",
            "bypasses are always preferable to town-centre roads.",
        ],
        "answer": 0,
        "explanation": "The paragraph says the difference between a good and a bad "
                       "redistribution 'is not whether the harm moved but who it "
                       "moved towards', and the bypass example is offered as "
                       "deliberate and defensible.",
        "trap": "Option 2 reads 'displacing' as evasion; the passage spends the "
                "paragraph distinguishing acceptable from unacceptable moves.",
        "shortcut": "A sentence of the form 'the difference is not X but Y' tells "
                    "you the criterion the author wants applied.",
    },
    {
        "prompt": "The author's attitude to reports that begin 'we do not yet know' is best described as",
        "options": [
            "impatient, because such reports delay decisions.",
            "approving, because unfinished counting can be more honest than early conclusions.",
            "neutral, since the wording of a report does not affect its value.",
            "sceptical, because councils may use uncertainty to avoid scrutiny.",
        ],
        "answer": 1,
        "explanation": "The passage says such a report 'is not weaker evidence "
                       "than one that has stopped counting early; it is often the "
                       "only honest kind'.",
        "trap": "Option 4 is a real-world objection the passage never raises; the "
                "author's only comment on such reports is favourable.",
        "shortcut": "For attitude questions, find the evaluative adjective the "
                    "author attaches: here, 'honest'.",
    },
    {
        "prompt": "Which of the following best states the passage's central claim?",
        "options": [
            "Pedestrianisation schemes should be abandoned until traffic data improve.",
            "Policies should be judged by the total distribution of effects, not by the place they targeted.",
            "Councils should be required to publish all measurements they collect.",
            "Displacing harm is acceptable only when it is unintentional.",
        ],
        "answer": 1,
        "explanation": "The passage moves from the square to the general rule that "
                       "the boundary of measurement should match the boundary of "
                       "the effect, and closes on asking 'who has it now'.",
        "trap": "Option 3 is a plausible recommendation but the passage never "
                "argues for publication; it argues about what to count.",
        "shortcut": "A central-claim option should cover every example, not just "
                    "the first one.",
    },
]

PASSAGE_2 = """The case for open access to scientific papers rests on an
argument that is hard to dispute and harder to implement. If the public pays for
research, the public should be able to read it. Most of the money is public, most
of the reading is not, and the gap is filled by subscription walls that the
researchers themselves never have to climb, because their institutions buy them
ladders. What makes the argument awkward is that someone must pay for the
machinery of publishing — the editing, the typesetting, the archiving, the
permanent record — and the subscription model, whatever its faults, did pay for
it.

The open access movement has largely answered this by moving the payment rather
than removing it. Authors, or their funders, pay a fee to publish, and the
article is free to read afterwards. The result looks like a transfer from
libraries to funders. It is also a transfer from well-funded laboratories to
badly funded ones, because a fee of two thousand pounds is a rounding error to
one department and a season's fieldwork to another. There is an uncomfortable
possibility here: a system designed to widen access to knowledge may end up
narrowing who can produce it.

Defenders of the model reply that publication fees are no worse than the
subscription system they replace, and in one sense they are right. The old
system also excluded people; it excluded readers rather than authors. But the
two exclusions are not symmetrical in their effects. A reader who cannot reach a
paper still knows it exists, can write to its author, and will often be sent a
copy. An author who cannot afford a fee has to choose between paying and not
publishing, and the choice falls hardest on those with the least institutional
support — early career researchers, scholars in poorer countries, and anyone
working outside a university.

The usual remedy proposed is a waiver. Publishers offer discretionary
reductions to authors from low-income institutions, and these do help. They also
place the decision in the hands of the party with an interest in the answer, and
they carry a stigma that a fee paid in full does not. A system in which the
poorest authors must apply for charity is not the same as a system in which they
compete on equal terms, even if both produce the same number of published
articles.

What the debate usually leaves out is that the real cost of publishing has
fallen enormously and the price has not followed. Typesetting that once required
a workshop is now a template. Distribution that once meant printing and postage
is now a server. That the fee has stayed high while the underlying cost has
collapsed suggests the fee is paying for something else — prestige, selectivity,
the maintenance of a brand that hiring committees are trained to recognise. That
may be a service worth paying for, but it is not the service the argument for
open access describes, and it should be defended in its own terms rather than
smuggled in under the heading of dissemination.
"""

SET_2 = [
    {
        "prompt": "The author says the public-access argument is 'hard to dispute and harder to implement' because",
        "options": [
            "the public has no interest in reading research.",
            "publishing has real costs that someone must continue to meet.",
            "researchers are unwilling to share their work.",
            "subscription prices have fallen in recent years.",
        ],
        "answer": 1,
        "explanation": "The first paragraph concedes the principle and then names "
                       "the obstacle: 'someone must pay for the machinery of "
                       "publishing', which the subscription model did fund.",
        "trap": "Option 3 contradicts the passage: researchers never face the "
                "walls themselves because their institutions buy access.",
        "shortcut": "After a concession, the word 'what makes this awkward' "
                    "introduces the real objection.",
    },
    {
        "prompt": "The 'uncomfortable possibility' in the second paragraph is that",
        "options": [
            "libraries will lose their budgets to publishing fees.",
            "a scheme meant to broaden readership may narrow the range of authors.",
            "funders will stop supporting research altogether.",
            "articles will become free before the costs are covered.",
        ],
        "answer": 1,
        "explanation": "The sentence reads: 'a system designed to widen access to "
                       "knowledge may end up narrowing who can produce it.'",
        "trap": "Option 1 is mentioned as a transfer, but it is described as a "
                "descriptive observation, not the uncomfortable possibility.",
        "shortcut": "When an author flags a possibility as uncomfortable, the "
                    "next clause states it in the author's own words.",
    },
    {
        "prompt": "The author considers the two kinds of exclusion 'not symmetrical' because",
        "options": [
            "readers can often obtain a paper by asking its author.",
            "readers are more numerous than authors.",
            "subscription fees are higher than publication fees.",
            "authors have always paid to publish.",
        ],
        "answer": 0,
        "explanation": "The passage contrasts a reader who 'can write to its "
                       "author, and will often be sent a copy' with an author who "
                       "'has to choose between paying and not publishing'.",
        "trap": "Option 3 is a cost comparison the passage declines to make; it "
                "says the fees are 'no worse', not lower.",
        "shortcut": "For a contrast, check which side of the contrast carries the "
                    "escape route the other side lacks.",
    },
    {
        "prompt": "The objection to waivers is that they",
        "options": [
            "are rarely offered by publishers.",
            "leave the decision with an interested party and mark their recipients.",
            "cost more to administer than they are worth.",
            "are available only to authors in low-income countries.",
        ],
        "answer": 1,
        "explanation": "The fourth paragraph says waivers 'place the decision in "
                       "the hands of the party with an interest in the answer' and "
                       "'carry a stigma that a fee paid in full does not'.",
        "trap": "Option 1 is denied by the passage, which says the waivers 'do "
                "help'.",
        "shortcut": "Two objections joined by 'and' usually each need to be "
                    "present in the right option.",
    },
    {
        "prompt": "The final paragraph suggests that high fees now mainly pay for",
        "options": [
            "typesetting and distribution.",
            "editorial labour and peer review.",
            "prestige and selectivity valued by hiring committees.",
            "archiving and permanent preservation.",
        ],
        "answer": 2,
        "explanation": "The passage lists typesetting and distribution as costs "
                       "that have collapsed, then says the fee 'is paying for "
                       "something else — prestige, selectivity, the maintenance of "
                       "a brand'.",
        "trap": "Option 2 sounds like the machinery named in paragraph one, but "
                "the author never claims it is expensive.",
        "shortcut": "A dash after 'something else' introduces exactly the list "
                    "the question asks for.",
    },
    {
        "prompt": "Which statement would the author most likely agree with?",
        "options": [
            "Publication fees should be abolished in favour of the subscription model.",
            "The case for prestige publishing can be made, but not as a case for access.",
            "Open access has failed and should be abandoned.",
            "Waivers solve the fairness problem if administered generously.",
        ],
        "answer": 1,
        "explanation": "The closing sentence asks that prestige be 'defended in "
                       "its own terms rather than smuggled in under the heading of "
                       "dissemination' — a defence is possible, but not this one.",
        "trap": "Option 4 is the remedy the passage examines and finds wanting on "
                "stigma and control, not on generosity.",
        "shortcut": "An 'agree with' option must survive every paragraph; the "
                    "author criticises the model, not open access itself.",
    },
]

PASSAGE_3 = """Every organisation that has tried to abolish meetings has
discovered that the meetings come back. The announcement is made, the calendar
is cleared, and within a quarter the weekly sync has returned under a new name
and a shorter agenda. The usual explanation is that managers like meetings. A
better one is that a meeting is not primarily a way of transmitting information.
It is a way of producing a decision that everyone present will afterwards treat
as legitimate, and legitimacy is not something a document can supply on its own.

Consider what a decision needs in order to hold. It needs to be made by someone
entitled to make it, it needs to be understood by the people who must act on it,
and it needs to be remembered as settled by the people who might otherwise
reopen it. A written note can do the second. It is poor at the first, because
authority is performed rather than recorded, and it is poor at the third,
because a note can always be answered with another note. What a meeting supplies
that a document cannot is the small social fact of having been in the room when
it was decided.

This is also why bad meetings are so hard to kill. A badly run meeting fails at
the second requirement — the people who must act on it leave confused — while
succeeding at the first and third. It has produced a decision that is
authoritative and settled but not understood. Organisations respond by adding a
follow-up meeting to explain the first one, which produces another authoritative
and settled decision, and the difficulty compounds. The meeting has not failed
as a meeting. It has done exactly what meetings do, on bad inputs.

The remedy that follows is not fewer meetings but better ones, and specifically
meetings that end with the people who must act able to say what they are going
to do. That sounds trivial and is not, because it changes what the meeting is
for. If the purpose is to have decided, the room can disperse once the senior
person has spoken. If the purpose is to have decided something the room can
carry out, the meeting cannot end until the carrying-out is understood, and the
silence that follows a decision is the thing to watch. A meeting that ends in
silence has usually settled something nobody can repeat.

None of this makes the meeting a good instrument. It is slow, it rewards
confidence over correctness, and it gives the most talkative person in the room
a weight they have not earned. The argument is narrower: the meeting persists
because it solves a problem that documents do not, and an organisation that
abolishes it without solving that problem will find itself holding meetings by
another name.
"""

SET_3 = [
    {
        "prompt": "The author rejects the explanation that 'managers like meetings' because",
        "options": [
            "managers attend fewer meetings than other staff.",
            "meetings serve a purpose that is not about information or preference.",
            "meetings are usually shorter than they appear.",
            "staff, not managers, schedule most meetings.",
        ],
        "answer": 1,
        "explanation": "The passage calls this 'the usual explanation' and offers "
                       "'a better one': a meeting produces a decision that those "
                       "present treat as legitimate.",
        "trap": "Option 4 is a factual claim about scheduling that the passage "
                "never makes.",
        "shortcut": "'The usual explanation is X. A better one is Y' means the "
                    "author endorses Y and not X.",
    },
    {
        "prompt": "According to the second paragraph, a written note is weakest at",
        "options": [
            "conveying information to people who must act.",
            "establishing that the decision was properly authorised.",
            "being remembered by the people who received it.",
            "being stored for future reference.",
        ],
        "answer": 1,
        "explanation": "The passage grades the three requirements: a note 'can do "
                       "the second' (being understood) but is 'poor at the first' "
                       "— being made by someone entitled to make it.",
        "trap": "Option 3 is a genuine weakness of notes, but the passage attaches "
                "it to the third requirement, after the first.",
        "shortcut": "When a passage numbers requirements, match the ordinal in the "
                    "question to the ordinal in the text.",
    },
    {
        "prompt": "A badly run meeting is hard to abolish because it",
        "options": [
            "produces no decision at all.",
            "produces a decision that is authoritative and settled but not understood.",
            "is required by the organisation's rules.",
            "confuses the people who did not attend.",
        ],
        "answer": 1,
        "explanation": "The third paragraph says such a meeting 'has produced a "
                       "decision that is authoritative and settled but not "
                       "understood', having succeeded at the first and third "
                       "requirements.",
        "trap": "Option 1 is the intuitive reading of 'bad', but the passage says "
                "the meeting 'has not failed as a meeting'.",
        "shortcut": "A 'but' inside the answer usually mirrors a 'but' in the "
                    "passage.",
    },
    {
        "prompt": "The author's test of whether a meeting should end is whether",
        "options": [
            "a decision has been recorded in the minutes.",
            "the most senior person present has spoken.",
            "everyone who must act can say what they will do.",
            "everyone present agrees with the decision.",
        ],
        "answer": 2,
        "explanation": "The fourth paragraph asks for 'meetings that end with the "
                       "people who must act able to say what they are going to "
                       "do'; silence after a decision is the warning sign.",
        "trap": "Option 2 is explicitly named as the insufficient condition: 'the "
                "room can disperse once the senior person has spoken' describes "
                "the weaker purpose.",
        "shortcut": "Two purposes are compared; the answer is the one the author "
                    "prefers, not the one he describes first.",
    },
    {
        "prompt": "The phrase 'settled something nobody can repeat' is used to describe",
        "options": [
            "a decision reached without discussion.",
            "a meeting that ended without the outcome being understood.",
            "a decision that was later reversed.",
            "a meeting that produced no written record.",
        ],
        "answer": 1,
        "explanation": "It closes the point that 'the meeting cannot end until the "
                       "carrying-out is understood', with silence as the sign that "
                       "the room has understood nothing it can pass on.",
        "trap": "Option 4 mistakes the passage's concern; the problem is "
                "understanding, not documentation.",
        "shortcut": "Read the sentence before a vivid phrase; it usually states "
                    "the plain version of the same idea.",
    },
    {
        "prompt": "Which best captures the passage's overall position?",
        "options": [
            "Meetings should be replaced by written decisions wherever possible.",
            "Meetings are inefficient but do work that documents cannot, so they should be improved rather than removed.",
            "Meetings are an unavoidable cost of organisational life and nothing can be done about them.",
            "Well-run meetings are always more efficient than written communication.",
        ],
        "answer": 1,
        "explanation": "The passage concedes that the meeting 'is slow, it rewards "
                       "confidence over correctness' and still argues it 'persists "
                       "because it solves a problem that documents do not'.",
        "trap": "Option 3 overstates: the final paragraph offers a specific remedy, "
                "so the author does not treat the cost as unchangeable.",
        "shortcut": "The correct summary carries both halves of the author's 'the "
                    "argument is narrower' concession.",
    },
]


def sets():
    """The three sets as (tag, passage, questions), in paper order."""
    return [("R1", PASSAGE_1, SET_1),
            ("R2", PASSAGE_2, SET_2),
            ("R3", PASSAGE_3, SET_3)]
