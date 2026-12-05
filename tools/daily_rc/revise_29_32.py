# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc29-rc32.

Same repair as the earlier revise_* modules: the key was authored as a full
clause carrying the argument and the distractors as fragments, so the key was
almost always the longest option. Only the option sets and explanations change
here. Passages, questions, question types, answer positions and the correct
answer's meaning are untouched.

Applied by tools/daily_rc/assemble.py, keyed by (passage id, question index).
"""

REVISIONS = {

# ---------------------------------------------------------------- rc29
('rc29', 0): dict(
    options=[
        "a feedback loop among institutions and prices, plus scarce supply",
        "fraud committed by the auction houses handling the record sales",
        "buyers who are irrational about the quality of what they purchase",
        "the superior quality of the work that reaches the top of the market",
    ],
    answer=0,
    why=("The second paragraph describes the loop among museums, biennials, critics and auction "
         "houses, and the third adds finite supply, the absence of close substitutes and the "
         "store-of-value motive. The passage explicitly denies fraud and irrationality as the "
         "explanations."),
),
('rc29', 1): dict(
    options=[
        "auction results are kept secret by the houses that record and report them",
        "art cannot in principle be evaluated by any reliable method at all",
        "the judging institutions are linked, so their agreement is no test",
        "critics are unqualified to rank artists in any meaningful or consistent way",
    ],
    answer=2,
    why=("The passage points at judgments that are 'connected to one another in ways that make them "
         "hard to test independently'. The issue is correlated judgment among linked institutions, "
         "not the impossibility of evaluating art or the competence of critics."),
),
('rc29', 2): dict(
    options=[
        "to defend the art market against every criticism made of it",
        "to suggest that markets of this kind should be regulated",
        "to argue that the prices reached are broadly accurate",
        "to separate genuine judgement from irrational behaviour",
    ],
    answer=3,
    why=("The sentence follows a description of each step as 'a genuine judgment made by someone "
         "responding to available information'. The author's claim is that the loop is unanchored "
         "to anything outside itself, not that its participants behave irrationally."),
),
('rc29', 3): dict(
    options=[
        "proof that the work in question is of excellent quality",
        "rational, given the information, inside an unanchored loop",
        "irrational behaviour that a sensible market would discourage",
        "a clear sign that the market is about to collapse sharply",
    ],
    answer=1,
    why=("The passage treats such a buyer as making 'a genuine judgment ... responding to available "
         "information', and it explicitly declines to predict a collapse. The objection is to the "
         "loop, not to the reasoning of any individual collector."),
),
('rc29', 4): dict(
    options=[
        "contempt for the market and for the people who buy at its top",
        "epistemic caution about what a price can actually tell us",
        "confidence that quality and price are entirely unrelated",
        "a demand for the regulation of auctions and of dealers",
    ],
    answer=1,
    why=("The passage limits what an inference from a price can support, without asserting that "
         "quality never matters: a price shows a consensus existed, not what the consensus was "
         "about. It declines to predict collapse, which tells against contempt."),
),

# ---------------------------------------------------------------- rc30
('rc30', 0): dict(
    options=[
        "a ban on regulating new technologies until the evidence is complete",
        "greater technical expertise among the lawmakers who draft the rules",
        "a presumption in favour of waiting until the harms are demonstrated",
        "a question about which instrument has errors we can undo",
    ],
    answer=3,
    why=("The final paragraph states the replacement question — if we are wrong in either direction, "
         "how much of the error can we undo? — and its rationale, that it is answerable by people "
         "who do not have to predict the future. The passage favours neither timing."),
),
('rc30', 1): dict(
    options=[
        "prohibition is always the most effective tool available to a regulator",
        "disclosure requirements are unnecessary and produce only paperwork",
        "the instrument chosen decides how costly a mistake will be to undo",
        "liability rules are ineffective because courts apply them unevenly",
    ],
    answer=2,
    why=("The paragraph's purpose is to show that 'regulation' bundles very different tools whose "
         "errors differ in cost and reversibility, so the choice of instrument, not only of timing, "
         "determines the price of being wrong."),
),
('rc30', 2): dict(
    options=[
        "regulators are biased towards action and dislike appearing idle",
        "courts move more slowly than legislatures and cannot keep pace",
        "industry opposes all regulation and lobbies against every instrument",
        "an unnecessary rule costs less than a wrong one, and so does delay",
    ],
    answer=3,
    why=("The third paragraph runs the comparison in both directions: an unnecessary disclosure "
         "costs paperwork while a wrong prohibition costs an industry, and an unnecessary delay "
         "costs time while one that permits an irreversible harm costs something unrecoverable. "
         "Reversibility is decisive in each."),
),
('rc30', 3): dict(
    options=[
        "waiting five years for the evidence to accumulate before acting at all",
        "a public campaign warning people against the technology in the meantime",
        "a requirement to disclose how the system behaves, with a review date",
        "a complete prohibition that stands until the evidence finally arrives",
    ],
    answer=2,
    why=("A disclosure requirement is the passage's example of an instrument whose error is cheap "
         "and easy to amend, and it also produces the information that later decisions need. The "
         "last two options are the extremes the passage's framing is designed to move past."),
),
('rc30', 4): dict(
    options=[
        "a complaint about the competence of the regulators who draft rules",
        "an approving statement of the practical virtue of the approach",
        "sarcasm, since nobody can really answer such a question in advance",
        "a claim that predicting the future is impossible in principle",
    ],
    answer=1,
    why=("The sentence is the passage's recommendation, presented as a virtue: the question becomes "
         "tractable for people who do not have to forecast. There is no charge against regulators "
         "anywhere in the passage, and the claim is about tractability, not impossibility."),
),

# ---------------------------------------------------------------- rc31
('rc31', 0): dict(
    options=[
        "consultation should be abandoned as a procedure in modern governance",
        "consultations are answered by far too many people to be usable",
        "legitimacy depends on conditions that are rarely specified",
        "officials are dishonest when they frame the questions asked",
    ],
    answer=2,
    why=("The first paragraph sets up the conditions — who is heard, how the question is framed, and "
         "whether the responses have an observable effect — and the remaining three examine one "
         "each. The passage calls the process valuable when its output connects to its input, and it "
         "explicitly denies dishonesty in framing."),
),
('rc31', 1): dict(
    options=[
        "the cost of running a consultation and of processing responses",
        "the gap between the affected population and those who respond",
        "the reluctance of officials to protect any interest at all",
        "the sheer number of responses that a consultation receives",
    ],
    answer=1,
    why=("The paragraph's point is that respondents are the organised and articulate, not a sample "
         "of the affected population. That gap between the two is what changes which interests end "
         "up protected in the eventual decision."),
),
('rc31', 2): dict(
    options=[
        "the practical value of broad public participation in decisions",
        "deliberate misrepresentation by the officials reading responses",
        "answers to a narrow question taken as answers to a wide one",
        "the technical difficulty of road engineering and of routing",
    ],
    answer=2,
    why=("The passage pre-empts the misreading: 'This is not dishonesty. It is the ordinary "
         "consequence of asking a narrow question and treating the answers as though they addressed "
         "a wide one.' The mechanism is framing rather than bad faith."),
),
('rc31', 3): dict(
    options=[
        "it will come to seem decorative; participation will fall",
        "legitimacy will improve because people were given a hearing",
        "the published summary of the responses will be inaccurate",
        "the proposed tax will be rejected by the public once announced",
    ],
    answer=0,
    why=("The fourth paragraph predicts exactly this degradation when output is disconnected from "
         "input: participants conclude the exercise was decorative and fewer answer next time. The "
         "second option is the claim the passage says is not true as a matter of course."),
),
('rc31', 4): dict(
    options=[
        "dismissive of consultation as a procedure worth conducting at all",
        "constructive: valuable, but only under conditions worth stating",
        "enthusiastic, and uncritical of how consultations are actually run",
        "convinced that officials act in bad faith when they consult",
    ],
    answer=1,
    why=("The passage affirms the value of the procedure conditional on its output being connected "
         "to its input, and it explicitly denies that officials act in bad faith when they frame a "
         "narrow question."),
),

# ---------------------------------------------------------------- rc32
('rc32', 0): dict(
    options=[
        "the biological species concept is simply wrong and should be dropped",
        "there are in fact more than twenty genuinely distinct species concepts",
        "conservation law should stop protecting species and protect habitats",
        "a species is a decision for a purpose, and conflict is informative",
    ],
    answer=3,
    why=("The final paragraph states this position, and the third explicitly declines to abandon the "
         "concept. The list of twenty concepts is presented as a set of tools, so treating it as a "
         "puzzle to be solved misreads the passage."),
),
('rc32', 1): dict(
    options=[
        "each serves a purpose, and is judged by how well it serves it",
        "the concepts are all equivalent and differ only in their wording",
        "biologists cannot agree about anything, and the field is confused",
        "the biological concept is the only one that is actually correct",
    ],
    answer=0,
    why=("The passage says 'Each is a tool for a purpose' and pairs each concept with the researcher "
         "who needs it. Utility, not truth, is the criterion being applied, which is why the "
         "multiplication is not evidence of confusion."),
),
('rc32', 2): dict(
    options=[
        "species do not really exist and the category should be abandoned",
        "the answer depends on the criteria, so a count must name them",
        "only molecular data can settle how many species there actually are",
        "species counts are arbitrary and therefore worthless as evidence",
    ],
    answer=1,
    why=("The passage's position is that counts are meaningful once the purpose is specified, not "
         "that they are arbitrary. The first option is a stronger metaphysical claim that the "
         "passage deliberately avoids making."),
),
('rc32', 3): dict(
    options=[
        "a form-based rule meets a breeding-based rule, as expected",
        "clear evidence that the curator has made a mistake in classification",
        "proof that the two specimens belong to a single interbreeding species",
        "a reason to rewrite the concept of species and to start again",
    ],
    answer=0,
    why=("The passage's point is that the concepts answer different questions, so a legal criterion "
         "based on form will diverge from one based on interbreeding. The author treats such "
         "conflicts as informative rather than as errors to be corrected."),
),
('rc32', 4): dict(
    options=[
        "their acceptance by the committees that have to use them",
        "their philosophical purity as definitions of a natural kind",
        "their usefulness for a purpose, including what they reveal",
        "their age, and the length of time they have been in use",
    ],
    answer=2,
    why=("The sentence says a concept that gave clean answers everywhere would 'hide the biology', "
         "which is an instrumental standard: concepts are judged by what the tool reveals rather "
         "than by its age or its acceptance."),
),

}
