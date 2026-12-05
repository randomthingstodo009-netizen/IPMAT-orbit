# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc09-rc16.

Same repair as revise_01_08.py: the key was authored as a full clause carrying
the argument and the distractors as fragments carrying one piece of it, so the
key was almost always the longest option and almost always the only option with
a subordinate clause. Only the option sets and explanations change here.
Passages, questions, question types and the correct answer's meaning are
untouched.

Applied by tools/daily_rc/assemble.py, keyed by (passage id, question index).
"""

REVISIONS = {

# ---------------------------------------------------------------- rc09
('rc09', 0): dict(
    options=[
        "newspapers were substantially better before the internet arrived on the scene at all",
        "the trouble with attention-funded media is the measurement",
        "paywalls are the solution to the decline in news quality",
        "readers are unable to judge the quality of what they read",
    ],
    answer=1,
    why=("The fourth paragraph says the complaint is more often about measurement than "
         "about truth, and the final paragraph declines to argue for paywalls and says the "
         "old model was not better, only differently distorted. The answer names the "
         "measurement claim; the others are positions the passage sets aside."),
),
('rc09', 1): dict(
    options=[
        "prices kept poorer readers out of the room, and that improved the quality",
        "newspapers were free to ignore what their advertisers wanted them to print",
        "payment tied editorial judgement to something other than raw volume alone",
        "advertisers subsidised serious journalism, which readers would not pay for",
    ],
    answer=2,
    why=("The passage says a publication could decline a large worthless audience and serve "
         "a small valuable one, because the price filtered who was in the room and connected "
         "editorial judgement to something besides volume. The answer states that. The "
         "others reverse the payment structure or attribute an independence the old model "
         "did not have."),
),
('rc09', 2): dict(
    options=[
        "it proves that the old arrangement was superior in almost every important respect",
        "it accepts that distortions are unavoidable, and it moves the question",
        "it shows that readers reliably punish manipulation when they see it",
        "it admits that good quality always attracts attention in the long run",
    ],
    answer=1,
    why=("The passage says this defence is the strongest and concedes the argument: the "
         "question was never whether distortions exist but which ones an arrangement makes "
         "visible. The answer states that move. Superiority is inverted by the author "
         "himself, and the other two are defences the passage has already examined."),
),
('rc09', 3): dict(
    options=[
        "readers will be manipulated more effectively than they were before",
        "the signal moves closer to editorial purpose, not counting mere presence",
        "no change at all, since editors ignore the metrics they are shown",
        "quality falls, because fewer readers will be reached by the new kind of metric",
    ],
    answer=1,
    why=("The passage locates the problem in a signal that does not distinguish an informed "
         "reader from one who is merely present. A metric built on return visits makes that "
         "distinction, so it moves towards the purpose rather than away from it. The other "
         "options assume the metric is ignored or that reach is the objective."),
),
('rc09', 4): dict(
    options=[
        "dismissive of their professional standards and of their judgement",
        "sympathetic, since the pressure is structural rather than personal",
        "admiring without qualification of how they have adapted to the change",
        "accusatory, since they have chosen volume over the public interest",
    ],
    answer=1,
    why=("The author writes that the consequence is not that editors become cynical, and "
         "describes an instrument failing rather than people misbehaving. The answer names "
         "that structural sympathy. Dismissal, admiration and accusation all make the "
         "passage a verdict on character, which is what it explicitly refuses to be."),
),

# ---------------------------------------------------------------- rc10
('rc10', 0): dict(
    options=[
        "whether narrow tests should be replaced with broader and more generous ones",
        "how the pressure that testing places on teachers might best be reduced",
        "who can verify a claim of learning, and at what cost to the wider system",
        "whether external assessment should be abandoned altogether in schools",
    ],
    answer=2,
    why=("The last paragraph states the useful question explicitly: not narrow versus broad "
         "but who is able to verify the claim, and at what cost. The answer is that question. "
         "Pressure reduction is what the author calls an improvement resting on the wrong "
         "assumption, and the other two are positions the passage does not argue for."),
),
('rc10', 1): dict(
    options=[
        "specifications of this kind simply cannot be written for arts subjects at all, ever",
        "the curriculum follows from what the test asks, so a new test changes the teaching",
        "tests are more important to a school than the teaching that comes before them",
        "tests should specify in detail exactly what every teacher is required to cover",
    ],
    answer=1,
    why=("The passage says the curriculum is an inference from the specification, which is a "
         "claim about the direction of influence rather than a prescription for detailed "
         "syllabi. The answer states that direction. The others either deny the possibility, "
         "rank test above teaching, or convert an inference into a mandate."),
),
('rc10', 2): dict(
    options=[
        "students tend to enjoy broad specifications considerably less than narrow ones",
        "being hard for a stranger to check, they let schools report unshown success",
        "they leave out arithmetic and the other checkable parts of the curriculum entirely",
        "they are much more expensive to administer than narrow tests are",
    ],
    answer=1,
    why=("The passage calls this trouble symmetrical and less often admitted, and names the "
         "problem exactly: a specification a stranger cannot check invites a school to report "
         "success it cannot demonstrate. The answer states that. Enjoyment, coverage and cost "
         "are not the named defect."),
),
('rc10', 3): dict(
    options=[
        "doing away with external assessment altogether in favour of trust",
        "the author's proposal: verifiable, sampled, explicit about its boundary",
        "a broad specification of the kind the passage says a stranger cannot check",
        "teaching to the test, which the passage has been arguing against from the start",
    ],
    answer=1,
    why=("All three features map onto the final paragraph: published specifications, external "
         "marking of a sample, and public acceptance that some things go unmeasured. The "
         "answer names that arrangement. The others are the two failures the passage "
         "distinguishes and the practice it began by describing."),
),
('rc10', 4): dict(
    options=[
        "hostile, treating the alternative as a excuse for avoiding scrutiny",
        "evasive, since the passage never says what it thinks the alternative is",
        "enthusiastic, treating breadth as the remedy for narrow measurement",
        "even-handed, setting its own defect beside the narrow test's defect",
    ],
    answer=3,
    why=("The passage deliberately calls the trouble symmetrical, refusing to let either "
         "failure settle the question, and it specifies what the broad alternative is before "
         "criticising it. The answer names that balance. Hostility, evasion and enthusiasm "
         "each misdescribe a paragraph that weighs two defects against each other."),
),

# ---------------------------------------------------------------- rc11
('rc11', 0): dict(
    options=[
        "the accuracy of the test that the programme happens to use",
        "how serious the disease being screened for is in the population",
        "whether early detection actually changes outcomes for patients",
        "how much public demand there is for the screening programme",
    ],
    answer=2,
    why=("The final paragraph says the useful measure is whether the people found early "
         "actually lived longer or better, and the third paragraph says seriousness cuts "
         "both ways. The answer names that measure. Test accuracy, disease seriousness and "
         "public demand are each considered and set aside."),
),
('rc11', 1): dict(
    options=[
        "argue that screening should be offered only to the seriously ill",
        "show that screening programmes are always harmful on balance",
        "prove that the tests used in screening ought to be more accurate",
        "rebut the view that serious disease alone justifies the harms",
    ],
    answer=3,
    why=("The paragraph's target is the advocate's move that harms are acceptable when the "
         "disease is serious, and the rebuttal is that seriousness raises the harm side too. "
         "The answer states that rebuttal. The others draw conclusions the paragraph does not, "
         "and two of them are stronger than anything the passage claims."),
),
('rc11', 2): dict(
    options=[
        "survival statistics of this kind are genuinely difficult to calculate correctly",
        "an earlier diagnosis date improves the statistic while nobody dies any later",
        "patients are often not honest with their doctors about symptoms",
        "doctors disagree about the underlying causes of death in these cases",
    ],
    answer=1,
    why=("The passage spells out the distortion: finding a disease earlier moves the date of "
         "diagnosis without necessarily moving the date of death, so the statistic improves "
         "while nobody is helped. The answer states that. Difficulty of calculation, patient "
         "honesty and disagreement about causes are not what the passage describes."),
),
('rc11', 3): dict(
    options=[
        "whether the particular test that was used is an accurate one for this disease",
        "whether the patients who were screened were satisfied with the programme overall",
        "whether the age at death in the screened group actually changed for the better",
        "whether the particular disease being screened for is a serious one or not",
    ],
    answer=2,
    why=("The passage distinguishes living longer from being diagnosed earlier, and says a "
         "programme can improve survival-from-diagnosis while helping nobody. The test of the "
         "distinction is when people died, not when they were told. The other options are "
         "questions the passage has already taught the reader to set aside."),
),
('rc11', 4): dict(
    options=[
        "express boredom with a topic that is largely arithmetic",
        "criticise researchers for lacking ambition in the questions they choose to ask",
        "suggest that screening is not worth studying or funding at all",
        "concede that the right measure is unglamorous while insisting that it matters",
    ],
    answer=3,
    why=("The construction pairs most useful with least exciting, so usefulness is set "
         "against appeal. The answer names that rhetorical concession. Boredom, a complaint "
         "about ambition and a suggestion that screening is not worth studying each read the "
         "phrase as a verdict on the topic rather than a concession about it."),
),

# ---------------------------------------------------------------- rc12
('rc12', 0): dict(
    options=[
        "streets should be treated as a commons rather than as a piece of infrastructure",
        "congestion charging is an unfair way of allocating scarce road space",
        "planners produce reports too quickly for anyone to argue with them",
        "the vocabulary of a debate settles the question before any evidence arrives",
    ],
    answer=3,
    why=("The last paragraph makes the point directly and the earlier ones build to it: the "
         "vocabulary chosen for the argument often settles it before the evidence arrives. "
         "The answer states that. The passage declines to choose between the two framings, "
         "noting an advantage to each, so it does not recommend the commons as a policy."),
),
('rc12', 1): dict(
    options=[
        "the revenue that congestion charging raises for the city",
        "the cost of relocating a bus stop to a different street",
        "the total capacity of the roadway, measured in vehicles per hour at the peak",
        "the users whose claims are informal and absent from official schedules",
    ],
    answer=3,
    why=("The hawker example makes the point: an occupancy that no schedule records, and a "
         "plan beginning from the schedule removes him without ever deciding to. The answer "
         "names those users. Revenue, relocation cost and capacity are all items the "
         "infrastructure framing makes visible rather than the commons framing."),
),
('rc12', 2): dict(
    options=[
        "redistribution of the revenue is politically impossible in practice",
        "congestion charging does not, in fact, reduce congestion at all in everyday practice",
        "the pricing account is accurate about the mechanism, and the dispute is not",
        "economists are largely indifferent to questions of fairness in allocation",
    ],
    answer=2,
    why=("The concession is that the pricing account is right about the mechanism and the "
         "dispute is about whether access should be a commodity at all. The answer states "
         "that. Impossibility, ineffectiveness and indifference are claims the passage "
         "does not make."),
),
('rc12', 3): dict(
    options=[
        "carriageway space cannot in principle be optimised at all",
        "the framing has already assumed that all claims are commensurable",
        "user classes have not been properly consulted before the study began at all",
        "the study will be too expensive to commission or to act on",
    ],
    answer=1,
    why=("This is the passage's own example of vocabulary settling the argument in advance: "
         "claimants become competitors for a quantity before any question of entitlement is "
         "asked. The answer states that. Impossibility, consultation and cost raise issues "
         "the passage never reaches."),
),
('rc12', 4): dict(
    options=[
        "a demand that planning should proceed more slowly and openly",
        "a dry observation that administrative convenience shapes the outcome",
        "an expression of guarded optimism about how cities are actually built",
        "a compliment to the planners who manage to deliver on time",
    ],
    answer=1,
    why=("The contrast is between the harder question and the one that produces a report by "
         "Friday, so the clause is wry about institutional pressure rather than approving or "
         "nostalgic. The answer names that observation. A demand for slowness, optimism and a "
         "compliment each miss the dryness of the remark."),
),
}
