"""Conversation analysis — the 2026 verbal block this set did not have.

The 2026 paper carried six questions on a shared academic dialogue, and 2025
carried six on a second one ("Conversation Analysis", 12 questions across the
two years, per a question-by-question tagging of all eight papers since 2019).
It is a distinct item type rather than a reading passage: the candidate has to
follow what each speaker is doing — conceding, redirecting, doubting a premise
— rather than what the passage states.

The block is written per paper and never reused: three papers need three
transcripts. Each is a real dialogue between two people who disagree, with the
disagreement carrying the questions, so an answer can be defended from the text
rather than from a general impression.
"""
from __future__ import annotations

TRANSCRIPTS = {}

TRANSCRIPTS[1] = {
    "title": "Museum acquisition",
    "passage": (
        "ARCHIVIST: We have been offered the Harrowby collection, and I think we "
        "should take it. Four hundred letters, complete, and the family is "
        "asking less than we spent on the renovation last year.\n\n"
        "DIRECTOR: I am not against the letters. I am against taking them this "
        "quarter. Two of the four rooms that could hold them are being "
        "re-roofed, and the third is promised to the school programme until "
        "March.\n\n"
        "ARCHIVIST: Storage is a solvable problem. If we lose the collection we "
        "will not see it again; the family has had two approaches from a "
        "dealer already.\n\n"
        "DIRECTOR: Then let us be honest about what we are weighing. A dealer "
        "would split the letters by correspondent, which would destroy the "
        "thing that makes them worth having. That is an argument for buying "
        "them and an argument for caring how we store them. It is not an "
        "argument for buying them in the week our roof is off.\n\n"
        "ARCHIVIST: You are assuming the dealer waits. I am assuming we ask the "
        "family to hold the collection for six weeks against a written "
        "undertaking.\n\n"
        "DIRECTOR: That I would sign today. What I will not do is sign for the "
        "acquisition and discover in March that we bought four hundred letters "
        "and a problem."
    ),
    "questions": [
        {
            "prompt": "The Director's first objection to the Archivist's proposal is that",
            "options": [
                "the collection is overpriced relative to its scholarly value.",
                "the museum cannot house the collection safely in the current quarter.",
                "the family has already approached a commercial dealer.",
                "the letters are not complete and would need to be supplemented.",
            ],
            "answer": 1,
            "explanation": (
                "The Director opens by granting the value of the letters -- 'I "
                "am not against the letters' -- and locates the disagreement in "
                "timing: this quarter, with two rooms being re-roofed and the "
                "third committed until March. Price is never objected to; the "
                "dealer is mentioned by the Archivist, not the Director; and "
                "completeness is the Archivist's point ('Four hundred letters, "
                "complete')."
            ),
            "shortcut": "Separate what the speaker grants from what the speaker disputes.",
            "trap": "Blaming the Director for a point the Archivist raised.",
        },
        {
            "prompt": "'It is not an argument for buying them in the week our roof is off.' "
                      "The rhetorical function of this sentence is to",
            "options": [
                "reject the Archivist's claim that the collection is at risk.",
                "concede the Archivist's strongest point while refusing the conclusion drawn from it.",
                "suggest that the roof repairs should be postponed instead.",
                "withdraw the Director's earlier objection about storage.",
            ],
            "answer": 1,
            "explanation": (
                "The sentence separates two things the Archivist had run "
                "together: the letters matter (which the Director accepts) and "
                "that settles when to buy them (which the Director denies). "
                "Granting a premise and then refusing the inference is a "
                "concession, not a rejection; the Director never proposes "
                "postponing the roof, and the storage objection is what the "
                "sentence restates rather than abandons."
            ),
            "shortcut": "A sentence that grants X and denies 'therefore Y' is conceding X.",
            "trap": "Reading any disagreement as a full rejection of the other speaker.",
        },
        {
            "prompt": "How does the Archivist respond to the Director's storage objection?",
            "options": [
                "By arguing that storage is a solvable problem and the opportunity is not recoverable.",
                "By accepting the objection and proposing a smaller purchase.",
                "By showing that the re-roofing can be completed earlier than planned.",
                "By questioning whether the Director has authority over rooms.",
            ],
            "answer": 0,
            "explanation": (
                "'Storage is a solvable problem' concedes the difficulty and "
                "denies that it is decisive, then supplies a reason for urgency "
                "-- two approaches from a dealer and no second chance. Nothing "
                "is said about a smaller purchase, about the roof timetable, or "
                "about the Director's authority."
            ),
            "shortcut": "Watch which objection a speaker answers and which one is set aside.",
            "trap": "Assuming an answer to an objection means the objection was accepted.",
        },
        {
            "prompt": "The Director's remark about a dealer splitting the letters by correspondent is used to",
            "options": [
                "warn that the collection would be worth less if broken up.",
                "show that the museum cannot afford to outbid a dealer.",
                "argue that the family is behaving unreasonably.",
                "concede that the Archivist's storage concerns are exaggerated.",
            ],
            "answer": 0,
            "explanation": (
                "Splitting by correspondent 'would destroy the thing that makes "
                "them worth having' -- the point is the loss of value on "
                "dispersal. The Director then turns it deliberately: 'an "
                "argument for buying them and an argument for caring how we "
                "store them'. That is a use of the Archivist's own point, not a "
                "claim about affordability, the family's conduct, or the "
                "seriousness of storage."
            ),
            "shortcut": "Ask what the illustration is doing in the argument, not what it describes.",
            "trap": "Taking 'a dealer would split them' as a complaint about money.",
        },
        {
            "prompt": "The sentence 'You are assuming the dealer waits' is best described as",
            "options": [
                "a concession to the Director's position.",
                "an accusation that the Director's reasoning rests on an unstated assumption.",
                "a restatement of the Director's own point about the roof.",
                "a proposal to withdraw the acquisition entirely.",
            ],
            "answer": 1,
            "explanation": (
                "'You are assuming' names a premise the other speaker has not "
                "defended, and the second half supplies the Archivist's "
                "alternative -- a six-week hold against a written undertaking. "
                "It is not a concession, because nothing is granted; it is not a "
                "restatement, because it attacks the premise rather than "
                "accepting it; and it is not a withdrawal, since the Archivist "
                "is arguing for the purchase throughout."
            ),
            "shortcut": "'You are assuming X' attacks a premise; it never grants one.",
            "trap": "Mistaking a challenge to an assumption for agreement about it.",
        },
        {
            "prompt": "Which best captures the difference between the two speakers' final positions?",
            "options": [
                "The Archivist wants the collection and the Director does not.",
                "They agree on the collection and disagree on whether to commit before the storage is ready.",
                "They disagree on the collection's value and agree on the storage problem.",
                "Both want to delay, but for different reasons.",
            ],
            "answer": 1,
            "explanation": (
                "The Director offers to sign the hold 'today', which only makes "
                "sense if the Director wants the letters too. The remaining "
                "disagreement is the order of operations: commit now or secure "
                "storage first. The first option overstates the split, the third "
                "reverses who grants what, and the fourth has the Archivist "
                "arguing for delay, which is the opposite of the transcript."
            ),
            "shortcut": "Locate the exact point of friction; agreement elsewhere is still agreement.",
            "trap": "Collapsing a disagreement about sequencing into a disagreement about goals.",
        },
    ],
}

TRANSCRIPTS[2] = {
    "title": "River restoration",
    "passage": (
        "ECOLOGIST: The weir should come out. It has not powered anything since "
        "the mill closed, it blocks the run for every migratory fish in the "
        "system, and the sediment behind it is the reason the lower reach has "
        "been scouring for twenty years.\n\n"
        "FLOOD OFFICER: I accept the fish. I do not accept that removing it is "
        "neutral for the town. That weir holds back a head of water, and the "
        "head is what keeps the level steady through August.\n\n"
        "ECOLOGIST: Steady for the three properties that draw from it, and low "
        "for everyone else. The modelling we commissioned in the spring has the "
        "river running higher in a dry year once the sediment moves.\n\n"
        "FLOOD OFFICER: Modelling is not a guarantee, and the residents who are "
        "unhappy in September will not be reading a model. What they will "
        "remember is that we took away the thing that held the water.\n\n"
        "ECOLOGIST: Then let us give them something better than a memory. If the "
        "weir comes out and the abstraction licences are varied in the same "
        "order, the three properties are covered and the river is connected.\n\n"
        "FLOOD OFFICER: Put the licence variation in writing before the removal "
        "and you have my support. Put the removal first and I will oppose it, "
        "not because I doubt your fish but because I have watched this council "
        "promise compensation before."
    ),
    "questions": [
        {
            "prompt": "The Flood Officer's position is best summarised as",
            "options": [
                "opposed to the removal on ecological grounds.",
                "persuaded on the ecology but not on the effect on the town.",
                "in favour of removal if the weir is replaced by a fish pass.",
                "opposed to any change until the modelling is repeated.",
            ],
            "answer": 1,
            "explanation": (
                "'I accept the fish' settles the ecology in the Ecologist's "
                "favour; 'I do not accept that removing it is neutral for the "
                "town' states the remaining objection. There is no ecological "
                "objection, no mention of a fish pass, and the modelling is "
                "described as insufficient rather than in need of repetition."
            ),
            "shortcut": "Separate the ground a speaker concedes from the ground still in dispute.",
            "trap": "Reading a conditional objection as outright opposition.",
        },
        {
            "prompt": "'Modelling is not a guarantee' functions in the exchange to",
            "options": [
                "dispute the accuracy of the Ecologist's spring study.",
                "deny that prediction can settle what residents will experience.",
                "demand that the Ecologist commission further work.",
                "concede that the river will run higher in a dry year.",
            ],
            "answer": 1,
            "explanation": (
                "The Officer does not attack the study's numbers; the objection "
                "is that a prediction is not the same as an outcome and will not "
                "answer the people affected. No further work is demanded, and "
                "nothing is conceded about dry-year levels -- that claim is left "
                "standing but treated as insufficient."
            ),
            "shortcut": "Distinguish doubting a claim from doubting that a claim is enough.",
            "trap": "Hearing scepticism about evidence where the doubt is about sufficiency.",
        },
        {
            "prompt": "What does the Ecologist offer that changes the shape of the disagreement?",
            "options": [
                "A commitment that the three properties will be protected by varying the licences.",
                "A promise that the sediment will be dredged before removal.",
                "A reduction in the scope of the project.",
                "An agreement to postpone removal until the autumn.",
            ],
            "answer": 0,
            "explanation": (
                "The offer is explicit: 'If the weir comes out and the "
                "abstraction licences are varied in the same order, the three "
                "properties are covered'. Dredging, a smaller scheme and an "
                "autumn timetable are all absent; the move is to answer the "
                "Officer's objection on its own terms."
            ),
            "shortcut": "Look for the sentence that names a condition the other speaker cares about.",
            "trap": "Assuming a compromise must reduce the project rather than protect its objectors.",
        },
        {
            "prompt": "The Flood Officer's closing condition reveals that the real obstacle is",
            "options": [
                "a disagreement about fish migration.",
                "the cost of varying the licences.",
                "a lack of trust that a promise of compensation will be kept.",
                "the council's legal inability to vary licences.",
            ],
            "answer": 2,
            "explanation": (
                "'I have watched this council promise compensation before' names "
                "the obstacle: past conduct, not present fact. The ecology is "
                "settled, cost is never mentioned, and legal authority is "
                "implied to exist because the Officer asks for the variation in "
                "writing."
            ),
            "shortcut": "When a speaker asks for something in writing, suspect a history.",
            "trap": "Reading a demand for procedure as a dispute about substance.",
        },
        {
            "prompt": "The Ecologist's reference to 'the three properties that draw from it, and low for everyone else' "
                      "is intended to",
            "options": [
                "deny that the weir keeps the level steady at all.",
                "argue that the benefit of the weir is concentrated and the cost is spread.",
                "propose that the three properties should find another supply.",
                "concede that the Flood Officer's concern is well founded.",
            ],
            "answer": 1,
            "explanation": (
                "The line redraws the distribution: a steady level for three "
                "abstractors, a low river for the rest. The Ecologist does not "
                "deny that the weir holds water -- the argument depends on it -- "
                "and offers no suggestion that the properties be cut off; the "
                "offer to vary licences shows the concern being answered rather "
                "than conceded."
            ),
            "shortcut": "Ask whose interests a comparison is designed to separate.",
            "trap": "Taking a redistribution argument as a denial of the underlying fact.",
        },
        {
            "prompt": "Both speakers would agree that",
            "options": [
                "the weir has no remaining economic function.",
                "the fish run is being blocked by the weir.",
                "the three properties should be compensated.",
                "the spring modelling is reliable.",
            ],
            "answer": 1,
            "explanation": (
                "'I accept the fish' is the Officer giving the Ecologist the "
                "blockage, and the Ecologist asserts it. The weir's economic "
                "uselessness is the Ecologist's claim only; compensation is the "
                "Ecologist's offer and the Officer's condition, not an agreed "
                "conclusion; and the modelling is exactly what the Officer "
                "declines to rely on."
            ),
            "shortcut": "For a 'both agree' question, find the ground one speaker has explicitly granted.",
            "trap": "Counting a proposal one side makes as a point both sides accept.",
        },
    ],
}

TRANSCRIPTS[3] = {
    "title": "Peer review",
    "passage": (
        "EDITOR: I want the replication study published, and I want it "
        "published with the original paper's authors given a right of reply in "
        "the same issue.\n\n"
        "REVIEWER: The reply is the part I would cut. It gives the original "
        "authors a second hearing on the same evidence, and readers will take "
        "the exchange as a draw when the numbers say it is not one.\n\n"
        "EDITOR: Readers will take it as a draw if we present it as a fight. If "
        "we present it as a record -- here is the original result, here is the "
        "attempt to reproduce it, here is what the original authors say about "
        "the attempt -- they can see for themselves which claim the evidence "
        "supports.\n\n"
        "REVIEWER: That assumes readers read the record in order. Most will "
        "read the abstract of the reply and stop.\n\n"
        "EDITOR: Then the reply gets a word limit and no abstract of its own. It "
        "becomes an appendix to the replication, not a paper alongside it.\n\n"
        "REVIEWER: An appendix changes my objection but does not remove it. I "
        "would still rather publish the replication alone and invite the "
        "response in the next issue, where it cannot be read as part of the "
        "finding."
    ),
    "questions": [
        {
            "prompt": "The Reviewer's objection to publishing the reply in the same issue is that",
            "options": [
                "the original authors were not given enough time to write it.",
                "its presence would make an unequal evidential position look like a balanced dispute.",
                "the reply would repeat material already in the original paper.",
                "the replication study is too weak to support publication.",
            ],
            "answer": 1,
            "explanation": (
                "'readers will take the exchange as a draw when the numbers say "
                "it is not one' is the objection: juxtaposition implies parity. "
                "Timing, repetition and the replication's quality are all "
                "unmentioned; the Reviewer's worry is about how the pairing will "
                "be read."
            ),
            "shortcut": "Ask what a layout or pairing implies, not only what it contains.",
            "trap": "Assuming an objection to placement is an objection to content.",
        },
        {
            "prompt": "The Editor's response to that objection is to",
            "options": [
                "deny that readers draw conclusions from presentation.",
                "propose a presentation that makes the evidential relation explicit.",
                "agree that the reply should be cut.",
                "argue that the original authors deserve a hearing regardless.",
            ],
            "answer": 1,
            "explanation": (
                "The Editor reframes the sequence as a record -- original "
                "result, replication attempt, response to the attempt -- so the "
                "relation between the claims is visible. The Editor never denies "
                "that presentation matters; that is precisely the ground of the "
                "reply. Nor is the reply cut or defended on grounds of fairness "
                "alone."
            ),
            "shortcut": "A reframing is a response: check what the new framing makes visible.",
            "trap": "Missing that the Editor concedes presentation matters and argues about how.",
        },
        {
            "prompt": "'Most will read the abstract of the reply and stop' is used to",
            "options": [
                "question whether readers will follow the Editor's proposed order.",
                "claim that abstracts are generally unreliable.",
                "propose that the reply should have no abstract.",
                "concede that the reply is worth publishing.",
            ],
            "answer": 0,
            "explanation": (
                "It attacks the premise of the Editor's record -- that readers "
                "read in order. The proposal to drop the abstract is the "
                "Editor's, made in the next turn; the Reviewer is predicting how "
                "readers will behave, not recommending the format. No concession "
                "about publishing the reply is made here."
            ),
            "shortcut": "Track who makes a proposal; attribution is often the trap.",
            "trap": "Crediting the second speaker with the first speaker's compromise.",
        },
        {
            "prompt": "The Editor's offer of 'a word limit and no abstract of its own' is best described as",
            "options": [
                "a withdrawal of the right of reply.",
                "a concession on form that preserves the substance of the reply.",
                "an acceptance of the Reviewer's position in full.",
                "a change of subject away from the Reviewer's objection.",
            ],
            "answer": 1,
            "explanation": (
                "The reply still appears, still in the same issue, but as an "
                "appendix without an abstract -- form is conceded, substance "
                "kept. It is not a withdrawal because the reply survives, not a "
                "full acceptance because the Reviewer wanted it moved to another "
                "issue, and not a change of subject because it answers the "
                "abstract objection directly."
            ),
            "shortcut": "Separate what a concession gives up from what it keeps.",
            "trap": "Treating a partial concession as total agreement.",
        },
        {
            "prompt": "The Reviewer's final position is that",
            "options": [
                "the reply should never be published.",
                "the objection is answered but a preference for sequencing remains.",
                "the replication should be withdrawn.",
                "the appendix format is unacceptable in principle.",
            ],
            "answer": 1,
            "explanation": (
                "'An appendix changes my objection but does not remove it' "
                "concedes the force of the compromise and then restates the "
                "residual preference -- a later issue, where the reply cannot be "
                "read as part of the finding. Publication is not refused, the "
                "replication is not questioned, and the appendix is not called "
                "unacceptable in principle."
            ),
            "shortcut": "'Changes but does not remove' signals a narrowed, surviving objection.",
            "trap": "Hearing a retained preference as a rejected compromise.",
        },
        {
            "prompt": "Which pair of statements would both speakers accept?",
            "options": [
                "The replication should be published. Presentation affects how findings are read.",
                "The reply should appear in a later issue. Abstracts mislead readers.",
                "The original authors deserve a right of reply. Readers weigh evidence carefully.",
                "The replication is conclusive. The reply is unnecessary.",
            ],
            "answer": 0,
            "explanation": (
                "The Editor opens by wanting the replication published and the "
                "Reviewer never disputes it. That presentation shapes "
                "interpretation is the Reviewer's objection and, by the second "
                "turn, the Editor's working assumption. The second option "
                "attributes the Reviewer's preference to both; the third relies "
                "on a faith in readers that the Reviewer explicitly lacks; the "
                "fourth overstates a study described only as an attempt to "
                "reproduce."
            ),
            "shortcut": "For a 'both accept' item, prefer the claim one side asserted and the other conceded.",
            "trap": "Letting a preference held by one speaker stand in for agreement.",
        },
    ],
}


def conversation_block(paper: int):
    """Six questions on one transcript, in the paper's order."""
    transcript = TRANSCRIPTS[paper]
    return transcript["passage"], transcript["questions"]


def conversation_nodes(paper: int):
    """Return (shared passage, item dicts) for the six conversation questions."""
    passage, questions = conversation_block(paper)
    out = []
    for q in questions:
        out.append({
            "topic": "Conversation Analysis",
            "difficulty": "Moderate",
            "prompt": q["prompt"],
            "passage": passage,
            "options": q["options"],
            "answer": q["answer"],
            "explanation": q["explanation"],
            "shortcut": q["shortcut"],
            "trap": q["trap"],
        })
    return passage, out
