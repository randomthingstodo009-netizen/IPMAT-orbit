"""The word-based blocks of the Indore verbal section, as the paper splits them.

Published analyses of the 2025 and 2026 papers agree on the vocabulary block:
twelve items, made up of three phrasal verbs, three idioms and six
double-or-triple-blank fillers. Our mocks had seven vocabulary items — five
single-word-in-context and two idioms — and no phrasal verbs at all, while
carrying six "conversation analysis" questions that appear in no paper. This
module supplies the missing three-and-three, so `build_varc` can drop the
invented block and still total 45.

Each item is a sentence whose blank is settled by one specific piece of
knowledge, and every wrong option is wrong for a nameable reason: the right
phrasal verb with the wrong particle, the idiom that means the opposite, the
one that is nearly right but intransitive. That is what the paper's own idiom
items do — 2026 asked "cost an arm and a leg" and "let the cat out of the bag",
both of which are decided by meaning in context rather than by definition
recall.

Sets are per paper: `PHRASAL[A]`, `IDIOMS[A]` and so on, so no two papers share
a stem. Run: python3 tools/indore_mocks/varc_words.py
"""
from __future__ import annotations

# --------------------------------------------------------------------------- #
# phrasal verbs: three per paper. The distractor sets are minimal pairs, so the
# answer turns on the particle, not on recognising a phrase as "advanced".
# --------------------------------------------------------------------------- #

PHRASAL = {
    "A": [
        {
            "prompt": "The audit was meant to be routine, but the discrepancies it "
                      "turned up were serious enough for the board to ___ the "
                      "quarterly results until the figures could be restated.",
            "options": ["hold back", "hold over", "hold down", "hold out"],
            "answer": 1,
            "explanation": "'Hold over' means to postpone something to a later date, "
                           "which is what a board does with results that cannot yet be "
                           "published. 'Hold back' is to withhold something from "
                           "someone; 'hold down' is to keep a job or suppress a price; "
                           "'hold out' is to resist or to last.",
            "shortcut": "Postponement is 'over'; suppression is 'back'.",
            "trap": "'Hold back' is the near miss: the results exist and are being "
                    "withheld, which is not what the sentence says — they are being "
                    "delayed.",
        },
        {
            "prompt": "Two of the five partners opposed the merger outright, and the "
                      "third, who had been expected to decide the vote, eventually "
                      "___ them.",
            "options": ["came round to", "came down on", "came up against", "came in for"],
            "answer": 0,
            "explanation": "'Came round to' means to be persuaded into agreeing with a "
                           "view one initially resisted, which fits a partner who "
                           "decides the vote for the motion. 'Came down on' is to "
                           "punish or to decide against; 'came up against' is to meet "
                           "an obstacle; 'came in for' is to receive criticism.",
            "shortcut": "The partner moves toward the motion: 'round to'.",
            "trap": "'Came down on' sounds decisive, but it means to reprimand or rule "
                    "against, which would have killed the merger rather than passed it.",
        },
        {
            "prompt": "The committee's report was three years late and covered eight "
                      "pages. Its own chair admitted that the delay had ___ whatever "
                      "value the findings might once have had.",
            "options": ["eaten into", "eaten away at", "eaten up", "eaten out"],
            "answer": 2,
            "explanation": "'Eaten up' — here in the sense of consumed entirely — is "
                           "what a delay does to value that no longer exists. 'Eaten "
                           "into' is to erode something gradually that still remains, "
                           "which the chair explicitly denies by saying 'might once "
                           "have had'; 'eaten away at' makes the same point; 'eaten "
                           "out' means to dine out or to corrode from within.",
            "shortcut": "If the value is gone rather than reduced, the verb is "
                        "'up', not 'into'.",
            "trap": "'Eaten into' is the natural phrase for erosion and is wrong only "
                    "because the sentence denies that anything is left.",
        },
    ],
    "B": [
        {
            "prompt": "The manuscript had been catalogued as an eighteenth-century "
                      "copy for a century. It was a reader who queried the "
                      "watermark, and the library ___ the probability that the "
                      "volume was in fact the original.",
            "options": ["woke up to", "put down to", "took to", "came down to"],
            "answer": 0,
            "explanation": "'Woke up to' is to become aware of something one had "
                           "not noticed, which is what a queried watermark "
                           "produces. 'Put down to' is to attribute a cause; 'took "
                           "to' is to begin to like or to adopt a habit; 'came down "
                           "to' is to be reducible to. Only the first can take a "
                           "probability as its object.",
            "shortcut": "The object is a fact one had overlooked, so the verb is "
                        "the one meaning 'realised'.",
            "trap": "'Came down to' contains 'to' and sounds analytical, but it "
                    "calls for a sum or a cause, not an unnoticed possibility.",
        },
        {
            "prompt": "For two years the two charities had competed for the same "
                      "donors. This year, short of funds, they decided to ___ a "
                      "joint appeal.",
            "options": ["get round to", "get together with", "get up to", "get by on"],
            "answer": 1,
            "explanation": "'Get together with' means to join forces with, which is "
                           "what two charities do when they pool an appeal. 'Get round "
                           "to' is to finally do a postponed task; 'get up to' is to "
                           "do something mischievous; 'get by on' is to manage with "
                           "limited resources.",
            "shortcut": "Joint action needs a verb of joining: 'together with'.",
            "trap": "'Get round to' is common and looks plausible next to 'decided "
                    "to', but it takes a task, not a partner.",
        },
        {
            "prompt": "The new evidence did not overturn the earlier finding so much "
                      "as ___ it: the same facts now supported a narrower claim.",
            "options": ["back up", "back onto", "back out of", "back down"],
            "answer": 0,
            "explanation": "'Back up' is to support, which is what evidence does to a "
                           "claim it has narrowed rather than refuted. 'Back out of' "
                           "is to withdraw from an agreement; 'back down' is to "
                           "retreat from a position; 'back onto' describes a building "
                           "that adjoins something.",
            "shortcut": "'Not X so much as Y' wants Y to be a qualification of X, so "
                        "the verb must be supportive.",
            "trap": "'Back down' reads naturally after 'did not overturn' but means the "
                    "opposite of support.",
        },
    ],
    "C": [
        {
            "prompt": "The ministry had promised the road for 2019. Five years later, "
                      "with the survey still unfinished, officials were reduced to "
                      "___ the deadline for a fourth time.",
            "options": ["putting off", "putting out", "putting up", "putting by"],
            "answer": 0,
            "explanation": "'Putting off' is postponing, which is what a fourth "
                           "deadline shift is. 'Putting out' is to extinguish or to "
                           "inconvenience; 'putting up' is to accommodate or to erect; "
                           "'putting by' is to save money.",
            "shortcut": "A deadline that moves later is 'put off'.",
            "trap": "'Putting up' collocates with 'with' and would require the "
                    "officials to be tolerating the delay rather than causing it.",
        },
        {
            "prompt": "The reviewer praised the book's scholarship and then, in a "
                      "single clause, ___ its central argument without offering any "
                      "evidence against it.",
            "options": ["brushed aside", "brushed up", "brushed off on", "brushed with"],
            "answer": 0,
            "explanation": "'Brushed aside' is to dismiss without engaging, which the "
                           "rest of the sentence spells out. 'Brushed up' means to "
                           "revise one's knowledge; 'brushed with' means to have a "
                           "brief encounter; 'brushed off on' is not idiomatic.",
            "shortcut": "Dismissal without argument is 'aside'.",
            "trap": "'Brushed off' alone can also mean dismissed, but it needs no "
                    "'on' and is not one of the options offered.",
        },
        {
            "prompt": "Nobody expected the small grant to ___ the whole laboratory, "
                      "but it was enough to keep the free clinic open for a year.",
            "options": ["shore up", "set up", "stir up", "sum up"],
            "answer": 0,
            "explanation": "'Shore up' is to support something that is weak or failing, "
                           "which is exactly the contrast the sentence draws between "
                           "funding the whole laboratory and merely keeping the clinic "
                           "open. 'Set up' is to establish; 'stir up' is to provoke; "
                           "'sum up' is to summarise.",
            "shortcut": "'Not enough to do everything, but enough to keep something "
                        "alive' is the 'shore up' frame.",
            "trap": "'Set up' is the tempting one for a laboratory, but the clinic is "
                    "already running, so nothing is being established.",
        },
    ],
}

# --------------------------------------------------------------------------- #
# idioms: three per paper, decided by meaning in context. The 2026 paper asked
# "cost an arm and a leg" and "let the cat out of the bag", both of which are
# settled by the sentence rather than by the dictionary.
# --------------------------------------------------------------------------- #

IDIOMS = {
    "A": [
        {
            "prompt": "The consultants spent four months producing a report that "
                      "repeated what the staff had said in the first week. Getting it "
                      "printed and bound, the finance officer noted drily, had ___",
            "options": ["cost an arm and a leg", "cost next to nothing",
                        "paid its way", "come cheap at the price"],
            "answer": 0,
            "explanation": "'Cost an arm and a leg' means to be extremely expensive, "
                           "and the dryness of the officer's remark depends on the "
                           "expense being disproportionate to a document that added "
                           "nothing. 'Cost next to nothing' and 'come cheap at the "
                           "price' say the opposite; 'paid its way' means it earned "
                           "back its cost.",
            "shortcut": "The complaint is about waste, so the idiom must be about "
                        "excessive cost.",
            "trap": "'Come cheap at the price' contains the idea of cost and is the "
                    "one option that reverses the officer's point.",
        },
        {
            "prompt": "For eleven months the departmental meeting had been the place "
                      "where nothing was decided. When the new secretary proposed to "
                      "abolish it, she was, in effect, ___",
            "options": ["preaching to the converted", "cutting off her nose to spite "
                        "her face", "flogging a dead horse", "taking the bull by the "
                        "horns"],
            "answer": 3,
            "explanation": "'Taking the bull by the horns' is confronting a difficult "
                           "situation directly, which abolishing a useless meeting is. "
                           "'Preaching to the converted' is arguing to people who "
                           "already agree; 'flogging a dead horse' is continuing "
                           "something pointless, which describes the meeting rather "
                           "than her proposal; 'cutting off her nose to spite her "
                           "face' is self-harm out of resentment.",
            "shortcut": "Acting on the problem rather than around it is 'bull by the "
                        "horns'.",
            "trap": "'Flogging a dead horse' fits the meeting perfectly and describes "
                    "the thing being abolished, not the act of abolishing it.",
        },
        {
            "prompt": "The bank's statement said the branch closure was 'driven by "
                      "changing customer behaviour'. Its own internal survey, released "
                      "by mistake, showed the branch was profitable. Someone had ___",
            "options": ["let the cat out of the bag", "put the cart before the horse",
                        "looked a gift horse in the mouth", "made a mountain out of a "
                        "molehill"],
            "answer": 0,
            "explanation": "'Letting the cat out of the bag' is revealing a secret "
                           "accidentally, and 'released by mistake' is the accident. "
                           "'Put the cart before the horse' is reversing cause and "
                           "effect; 'looking a gift horse in the mouth' is questioning "
                           "the value of something given; 'making a mountain out of a "
                           "molehill' is exaggerating a small problem.",
            "shortcut": "An accidental release of hidden information is the cat and "
                        "the bag.",
            "trap": "'Put the cart before the horse' fits a contradiction between two "
                    "statements, but nothing here is out of order — something hidden "
                    "simply came out.",
        },
    ],
    "B": [
        {
            "prompt": "The new head of department inherited four unfunded commitments "
                      "and a staff that had not been consulted for two years. Nobody "
                      "envied her; she had been handed ___",
            "options": ["a poisoned chalice", "a blank cheque", "a fair deal",
                        "the lion's share"],
            "answer": 0,
            "explanation": "'A poisoned chalice' is a responsibility that is offered as "
                           "an honour and turns out to be damaging, which is exactly "
                           "the contrast between the appointment and the four "
                           "unfunded commitments. 'A blank cheque' is unlimited "
                           "authority or money; 'the lion's share' is the largest "
                           "part; 'a fair deal' is even treatment.",
            "shortcut": "Something that looks like a gift and is not: the chalice.",
            "trap": "'A blank cheque' suggests freedom, which is the opposite of "
                    "inheriting commitments.",
        },
        {
            "prompt": "The two historians had been arguing in print for a decade. "
                      "Reading the new introduction, one realised that they had been "
                      "___ : both assumed the same disputed date.",
            "options": ["at cross purposes", "at daggers drawn", "in the same boat",
                        "on the same page"],
            "answer": 0,
            "explanation": "'At cross purposes' is misunderstanding each other while "
                           "believing you are discussing the same thing, which is what "
                           "a shared false assumption produces. 'At daggers drawn' is "
                           "open hostility, which they had, but it does not explain "
                           "the realisation; 'on the same page' and 'in the same boat' "
                           "would mean agreement.",
            "shortcut": "A shared assumption that makes an argument miss its point is "
                        "the 'cross purposes' frame.",
            "trap": "'At daggers drawn' describes the decade of argument accurately "
                    "and explains nothing about the introduction.",
        },
        {
            "prompt": "The council approved the plan in June, withdrew it in July, "
                      "reinstated it in September and suspended it again in "
                      "November. By December nobody could say the policy had any "
                      "direction at all: it was, as one resident put it, ___",
            "options": ["neither here nor there", "all at sea", "a case of sour "
                        "grapes", "a bolt from the blue"],
            "answer": 1,
            "explanation": "'All at sea' is bewildered and without direction, which is "
                           "what four reversals produce and what the resident says "
                           "explicitly. 'Neither here nor there' means irrelevant; "
                           "'sour grapes' is pretending to despise what one cannot "
                           "have; 'a bolt from the blue' is a complete surprise.",
            "shortcut": "The sentence names the meaning — 'no direction' — and the "
                        "idiom must name it too.",
            "trap": "'Neither here nor there' contains a similar sense of vagueness but "
                    "means unimportant, not directionless.",
        },
    ],
    "C": [
        {
            "prompt": "The firm had lost money in each of the last six quarters. Its "
                      "annual report nonetheless described the year as one of "
                      "consolidation, which the trade press took to be ___ for a loss.",
            "options": ["a euphemism", "an understatement", "a mixed blessing",
                        "a sore point"],
            "answer": 0,
            "explanation": "The trade press reads 'consolidation' as a mild word "
                           "standing in for an unpleasant one, which is a euphemism. "
                           "An understatement would understate a quantity rather than "
                           "rename a loss; 'a mixed blessing' is something with good "
                           "and bad effects; 'a sore point' is a sensitive subject.",
            "shortcut": "A polite word replacing an ugly one is a euphemism.",
            "trap": "'An understatement' is close, but the report is not making the "
                    "loss sound smaller — it is not mentioning it.",
        },
        {
            "prompt": "The panel had three months and forty applications. Reading them "
                      "in the order they arrived, it had approved the first six before "
                      "noticing that they were all from one department. The chair "
                      "called a halt, warning against ___",
            "options": ["jumping to conclusions", "sitting on the fence",
                        "throwing in the towel", "resting on one's laurels"],
            "answer": 0,
            "explanation": "'Jumping to conclusions' is deciding before the evidence is "
                           "in, which is what approving the first six without reading "
                           "the rest would be. 'Sitting on the fence' is refusing to "
                           "decide; 'throwing in the towel' is giving up; 'resting on "
                           "one's laurels' is relying on past success.",
            "shortcut": "The error is a decision taken too early, so the idiom must be "
                        "about haste in judging.",
            "trap": "'Sitting on the fence' is also about decisions but names the "
                    "opposite failure.",
        },
        {
            "prompt": "The committee spent two hours on the colour of the signage and "
                      "four minutes on the budget, which had already overspent by a "
                      "fifth. A member who had said nothing all morning finally "
                      "observed that they were ___",
            "options": ["barking up the wrong tree", "making a rod for their own back",
                        "putting the cart before the horse", "beating about the bush"],
            "answer": 2,
            "explanation": "'Putting the cart before the horse' is attending to what "
                           "should come second before what should come first, which is "
                           "the signage-before-budget order exactly. 'Barking up the "
                           "wrong tree' is pursuing a mistaken line of inquiry; "
                           "'making a rod for their own back' is creating future "
                           "trouble for oneself; 'beating about the bush' is avoiding "
                           "the point.",
            "shortcut": "The complaint is about order, not about error or evasion.",
            "trap": "'Barking up the wrong tree' fits a wasted two hours but says "
                    "nothing about the sequence the member is objecting to.",
        },
    ],
}

# --------------------------------------------------------------------------- #
# one more single-blank completion per paper, to reach the paper's five
# --------------------------------------------------------------------------- #

EXTRA_COMPLETION = {
    "A": {
        "prompt": "The proposal was elegant, cheap and would have solved the problem "
                  "in a week. It was rejected because the officer who had first "
                  "suggested it had since been transferred, which tells you more "
                  "about the department than about the proposal. The decision was "
                  "___ rather than reasoned.",
        "options": ["capricious", "deliberate", "unanimous", "provisional"],
        "answer": 0,
        "explanation": "The sentence sets up a good proposal rejected for an "
                       "irrelevant personal reason, and 'rather than reasoned' "
                       "requires a word meaning decided by whim. 'Deliberate' is the "
                       "direct opposite of what the contrast asks for; 'unanimous' "
                       "describes how many agreed, not why; 'provisional' means "
                       "temporary.",
        "shortcut": "'Rather than reasoned' tells you the blank is unreasoned.",
        "trap": "'Deliberate' is the natural partner of 'decision' and is the reverse "
                "of the required meaning.",
    },
    "B": {
        "prompt": "He had read the file twice, interviewed everyone named in it and "
                  "still could not say what had happened. His report was admirable "
                  "for being ___ : it set out what was known, what was inferred and "
                  "what was simply unknown.",
        "options": ["scrupulous", "tentative", "exhaustive", "evasive"],
        "answer": 0,
        "explanation": "The colon explains the praise — the report distinguishes "
                       "evidence from inference from ignorance, which is "
                       "scrupulousness. 'Tentative' would mean hesitant, and the "
                       "report is decisive about what it does not know; 'exhaustive' "
                       "describes coverage, not care; 'evasive' is the opposite of "
                       "the praise.",
        "shortcut": "The colon after the blank defines it: care in separating "
                    "evidence from inference.",
        "trap": "'Exhaustive' fits 'read the file twice and interviewed everyone' but "
                "the colon points to care, not completeness.",
    },
    "C": {
        "prompt": "The town's flood defence had been designed for a once-in-fifty-"
                  "years event. It failed in the third year running, and the inquiry "
                  "found the design sound. The failure was not the engineer's but "
                  "the statistician's: the estimate of the risk had been ___",
        "options": ["too sanguine", "too conservative", "too technical",
                    "too expensive"],
        "answer": 0,
        "explanation": "The design was sound but the risk was underestimated, so the "
                       "estimate was too optimistic — too sanguine. 'Too "
                       "conservative' would mean the estimate overstated the risk, "
                       "which would have made the defence stronger, not weaker.",
        "shortcut": "A defence that fails sooner than designed was designed against "
                    "too small a risk.",
        "trap": "'Too conservative' sounds like a criticism of an estimate and means "
                "the opposite of what the inquiry found.",
    },
}


# Set D's phrasal verbs and idioms live in varc_set_d.py, where the rest of that
# set is written, rather than being split across two files.
def _set_d():
    import varc_set_d as D
    return D.PHRASAL_D, D.IDIOMS_D, D.FILLER_D


def blocks(paper: str):
    """(phrasal verbs, idioms, extra completion) for one paper."""
    if paper == "D":
        return _set_d()
    assert paper in PHRASAL, paper
    return PHRASAL[paper], IDIOMS[paper], EXTRA_COMPLETION[paper]


if __name__ == "__main__":  # pragma: no cover
    for key in ("A", "B", "C"):
        pv, idm, comp = blocks(key)
        print(f"{key}: {len(pv)} phrasal verbs, {len(idm)} idioms, 1 completion")
        for group in (pv, idm, [comp]):
            for item in group:
                assert len(item["options"]) == 4, item["prompt"][:40]
                assert len(set(item["options"])) == 4, item["options"]
                assert 0 <= item["answer"] < 4
        print("   options distinct and keys in range")
