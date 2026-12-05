# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc13-rc16.

Same repair as revise_01_08.py and revise_09_16.py: the key was authored as a
full clause carrying the argument and the distractors as fragments carrying one
piece of it, so the key was almost always the longest option and almost always
the only option with a subordinate clause. Only the option sets and
explanations change here. Passages, questions, question types, answer positions
and the correct answer's meaning are untouched.

Applied by tools/daily_rc/assemble.py, keyed by (passage id, question index).
"""

REVISIONS = {

# ---------------------------------------------------------------- rc13
('rc13', 0): dict(
    options=[
        "the literal-versus-purposive choice allocates authority, and is seldom admitted",
        "judges should always follow the literal words, whatever the result of doing so",
        "legislatures draft carelessly, so courts should repair statutes as they think fit",
        "the common law handles statutory interpretation better than Parliament ever does",
    ],
    answer=0,
    why=("The final paragraph locates the real question as how much a court may correct for "
         "legislative clumsiness and criticises the pretence that no choice is being made. The "
         "passage gives serious arguments to both readings and endorses neither, so the answer "
         "is the diagnosis of the choice, not a recommendation of one side."),
),
('rc13', 1): dict(
    options=[
        "predictability comes from not reopening the merits in every individual case",
        "rules are unjust by nature and cannot be made fair by any amount of drafting",
        "statutes should be kept as short as possible so courts cannot extend their reach",
        "judges should be denied access to evidence about the circumstances of the case",
    ],
    answer=0,
    why=("The preceding sentence contrasts the judge who weighs every circumstance afresh, who "
         "might reach a better result, with a system 'in which nobody could plan'. 'What it "
         "refuses to hear' is therefore the individual merits, and the gain is predictability."),
),
('rc13', 2): dict(
    options=[
        "bicycles and ambulances are not really vehicles in the legal sense at all",
        "statutes should be read literally even where the result is obviously absurd",
        "the drafters of the statute were careless about the examples they chose",
        "a rule's words and its purpose can diverge, forcing a court to choose",
    ],
    answer=3,
    why=("Both are literally vehicles and neither fits the drafter's aim, which is exactly the "
         "divergence that generates the two judicial responses described in the next sentences. "
         "The example illustrates the choice; it does not settle which reading is right."),
),
('rc13', 3): dict(
    options=[
        "apply the literal words of the rule and exclude the placard from the library",
        "decline to hear the case because the statute says nothing about handwriting",
        "say openly which reading it adopts instead of presenting it as compelled",
        "defer to the library's own view of what its rule was meant to cover",
    ],
    answer=2,
    why=("The author's complaint is about concealment of the choice, not about which way it "
         "goes: 'a candid judgment would say so'. The first option assumes a preference for "
         "literalism that the passage nowhere asserts, and the other two abdicate the decision."),
),
('rc13', 4): dict(
    options=[
        "a straightforward endorsement of judges making policy in the difficult cases",
        "a welcoming remark, treating judicial legislation as harmless in practice",
        "an ironic charge that concealment enables the very thing it denies itself",
        "a neutral description of how judgments are normally written and reasoned",
    ],
    answer=2,
    why=("The sentence says the fiction is not a defence against the charge 'but an invitation to "
         "it', so concealment makes the thing more likely. That is a criticism with a twist, not "
         "a welcome, an endorsement or a description."),
),

# ---------------------------------------------------------------- rc14
('rc14', 0): dict(
    options=[
"the failure of the new seed varieties in the districts without assured water",
        "the need for land reform, which the programme never seriously attempted",
        "how a conditional success came to be read as though it were general",
        "how a conditional success came to be read as a general one, in the end"
    ],
    answer=3,
    why=("The final paragraph states this explicitly, and the author praises the varieties' "
         "contribution to food supply, ruling out the first and third options. Land reform is "
         "called 'true and unhelpful' and is a correction, not the lesson drawn."),
),
('rc14', 1): dict(
    options=[
        "the regions refused to adopt the new seeds when they were offered them",
        "a shortcoming in the technology's preconditions was placed on the regions",
        "those regions had no agriculture worth studying or counting in the returns",
        "yields in those regions fell sharply once the new varieties arrived there",
    ],
    answer=1,
    why=("The following paragraphs argue that the failure was relational, since the package needed "
         "water and credit, yet the description attaches the deficiency to the place itself. That "
         "relocation of the shortcoming is what the phrase 'defined as unimproved' describes."),
),
('rc14', 2): dict(
    options=[
        "it names the right measures but not why they could not be passed",
        "the yield statistics on which the correction rests were falsified",
        "the measures were tried in the 1970s and produced no measurable result",
        "land reform would not have changed the distribution of the gains at all",
    ],
    answer=0,
    why=("The passage says the measures were 'politically blocked for reasons that had nothing to "
         "do with agronomy', so the correction is accurate but empty as an explanation of the "
         "outcome, which is why the author turns to how success was measured instead."),
),
('rc14', 3): dict(
    options=[
        "a place whose farmers lack the aptitude for modern methods of irrigation",
        "straightforward evidence that drip irrigation does not really work",
        "a place that differs in its conditions rather than being deficient",
        "a success that has not yet had time to show its full potential in practice",
    ],
    answer=2,
    why=("The passage's warning is that failure under unmet preconditions gets read as a defect in "
         "the place, and it recommends the opposite reading: a place that differs in conditions "
         "rather than lacks something. The first option states the misreading the author criticises."),
),
('rc14', 4): dict(
    options=[
        "nostalgic for the pre-1965 agriculture that the new varieties displaced",
        "appreciative of the gains, critical of what was inferred from them",
        "hostile to the programme and to the agronomists who promoted it abroad",
        "neutral, offering no view on either the gains or the inferences drawn",
    ],
    answer=1,
    why=("The fourth paragraph concedes a real contribution to food supply and says withdrawal "
         "would have caused hunger, while the rest of the passage criticises what was inferred "
         "from the demonstration. The view is therefore mixed rather than nostalgic or neutral."),
),

# ---------------------------------------------------------------- rc15
('rc15', 0): dict(
    options=[
        "the mind-body problem is a pseudo-problem produced by confused language",
        "the explanatory gap shows that experience cannot be fully physical",
        "both responses are bets on science, so neither is the modest one",
        "the gap is certain to be closed once the science of the brain matures",
    ],
    answer=2,
    why=("The final paragraph does exactly this, and the author describes both responses as "
         "uncomfortable rather than endorsing either. The second and fourth options are each one "
         "of the bets described, not the author's own claim."),
),
('rc15', 1): dict(
    options=[
        "ordinary gaps involve no first-person reports of the experience at all",
        "the concepts on both sides exist, so the task is to connect them",
        "ordinary gaps are in principle impossible to close by any means",
        "ordinary gaps concern remote objects such as the sun's interior",
    ],
    answer=1,
    why=("The second paragraph defines the ordinary case by saying 'the concepts on both sides are "
         "already in place', so the discovery is a matter of finding the connection. The other "
         "options deny that, or mistake one of the passage's examples for the definition."),
),
('rc15', 2): dict(
    options=[
        "the premise that first-person reports are systematically unreliable",
        "the premise that completeness could be recognised from the outside",
        "the premise that physics is at present an incomplete science",
        "the premise that brain events are the causes of the experiences",
    ],
    answer=1,
    why=("The passage says the argument's success 'depends on a premise that is rarely examined' "
         "and then names it: that a complete physical account could be recognised as complete "
         "from outside. The other options are not offered as that premise."),
),
('rc15', 3): dict(
    options=[
        "a bet about future science, dressed as a rejection of excess",
        "a neutral observation about how the science has developed so far in practice",
        "a proof that consciousness will turn out to be entirely physical",
        "a modest empirical finding about the current state of the evidence",
    ],
    answer=0,
    why=("This maps onto the second response, and the passage's closing point is that such a "
         "prediction 'cannot be verified in advance'. The criticism is of the rhetorical framing "
         "that presents a bet as the modest option, not of the bet itself."),
),
('rc15', 4): dict(
    options=[
        "an endorsement of the dualist position on the mind-body question",
        "a corrective to the assumption that one side is the cautious one",
        "a complaint about the impoliteness of the participants in the debate",
        "a compliment paid to both sides for the restraint they each show",
    ],
    answer=1,
    why=("The sentence denies that either side has a monopoly on restraint: both are bets about the "
         "future of a discipline. It corrects how the debate is framed rather than praising "
         "anyone or choosing a doctrine."),
),

# ---------------------------------------------------------------- rc16
('rc16', 0): dict(
    options=[
        "living standards rose steadily through the industrial revolution",
        "the debate is unresolvable and therefore of no historical importance",
        "living standards fell for the households that lived through the period",
        "neither source observes the household whose standard is in question",
    ],
    answer=3,
    why=("The final paragraph is explicitly deflationary: both bodies of evidence are sound, and "
         "neither observes the unit that matters. The first and third options are the rival "
         "positions the passage refuses, and the second adds a judgement of unimportance the "
         "author does not make."),
),
('rc16', 1): dict(
    options=[
        "the surviving records are unreliable and were often altered later",
        "wages are a poor measure of welfare in any period whatsoever",
        "the series cover far too long a period to be compared across",
        "they observe one wage, not the household's patchwork of sources",
    ],
    answer=3,
    why=("The passage grants that the records are sound and then identifies the mismatch in unit: "
         "a single full-time male wage against a household's combined and largely unrecorded "
         "resources. The first option contradicts the passage's own concession."),
),
('rc16', 2): dict(
    options=[
        "overstates the improvement that it appears to show",
        "proves that living standards fell rather than rose",
        "is fabricated by historians with a case to make",
        "is more reliable than the wage data on the same period",
    ],
    answer=0,
    why=("New goods are counted while lost access to commons or garden produce is not, so the "
         "record tilts towards apparent improvement. The passage treats the evidence as sound "
         "but biased in coverage, not fabricated and not proof of decline."),
),
('rc16', 3): dict(
    options=[
        "the earnings data must be wrong and should be revised downwards",
        "living standards clearly rose, since more goods were in the home",
        "both findings can be true; the household question stays open",
        "living standards clearly fell, since earnings did not keep pace",
    ],
    answer=2,
    why=("The passage insists both records can be true and that neither settles the household "
         "question, which needs evidence about the household's other resources and what it gave "
         "up. The other options each collapse a distinction the passage maintains."),
),
('rc16', 4): dict(
    options=[
        "a narrower answer is a real result, if a smaller one",
        "economic history as a discipline should be abandoned",
        "prices fell during the period, so real incomes rose",
        "the century of argument has been a waste of scholarly effort",
    ],
    answer=0,
    why=("The author explains the debate's length charitably, saying each side asked its documents "
         "a question they were not built to answer, and treats the narrower conclusion as the "
         "defensible one. 'Deflationary' describes a reduced claim, not futility."),
),

}
