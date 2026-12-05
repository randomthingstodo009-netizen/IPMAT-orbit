# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc17-rc20.

Same repair as revise_01_08.py, revise_09_16.py and revise_13_16.py: the key
was authored as a full clause carrying the argument and the distractors as
fragments carrying one piece of it, so the key was almost always the longest
option. Only the option sets and explanations change here. Passages, questions,
question types, answer positions and the correct answer's meaning are
untouched.

Applied by tools/daily_rc/assemble.py, keyed by (passage id, question index).
"""

REVISIONS = {

# ---------------------------------------------------------------- rc17
('rc17', 0): dict(
    options=[
        "whether total employment will fall, as the early forecasts predicted",
        "how the gains and the risks are spread among those whose tasks dissolve",
        "how best to retrain workers displaced from the middle of the labour market",
        "whether machines will become more capable than the people who run them",
    ],
    answer=1,
    why=("The final paragraph states this directly: the interesting question is not how many jobs "
         "exist but how gains and risks are distributed across the people whose tasks are "
         "dissolved, and a policy watching only the employment rate will report success "
         "accurately while people are made worse off. Retraining appears as a standard answer the "
         "passage finds insufficient, so it is a partial measure, not the thesis."),
),
('rc17', 1): dict(
    options=[
        "ignored the capital cost of installing the machines in the first place",
        "overestimated the number of workers that firms would need to hire",
        "treated a job as a single unit rather than as a bundle of tasks",
        "underestimated how capable and how cheap the machines would become",
    ],
    answer=2,
    why=("The passage says a job is a bundle of tasks that automation dissolves and reassembles. "
         "The forecasting error was in the unit of analysis, not in optimism about machines, which "
         "the passage expressly denies having been the problem."),
),
('rc17', 2): dict(
    options=[
        "retraining programmes in most countries are badly funded and poorly run",
        "workers who lose middle-skill jobs refuse to retrain for anything else",
        "the new jobs at either end require no skills that can be taught at all",
        "the middle is far from both ends, so the usual proximity is missing",
    ],
    answer=3,
    why=("The passage specifies that retraining 'works best for people whose old job is close to a "
         "new one, which is precisely not the case for the hollowed-out middle'. The difficulty is "
         "the distance between the old job and either destination, not the funding or the "
         "willingness of the workers."),
),
('rc17', 3): dict(
    options=[
        "outsourcing is what causes firms to automate the tasks in the first place",
        "piece rates are a more efficient way of paying for work than wages are",
        "the same property drives automation and contracting, the latter first",
        "contractors turn out to be more productive than employees doing the same task",
    ],
    answer=2,
    why=("The passage says the same feature of a task makes it a candidate for both a machine and a "
         "piece rate, 'and the piece rate usually arrives first because it is cheaper to install'. "
         "The first option reverses the causal direction the author gives."),
),
('rc17', 4): dict(
    options=[
        "an ironic criticism of a measure that is correct and irrelevant",
        "a technical term borrowed from the economics of measurement and its methods",
        "a defence of employment statistics mounted against their many critics",
        "praise for careful and honest statistical work by the agencies producing it",
    ],
    answer=0,
    why=("The statistic would accurately report success through a period in which many people were "
         "made worse off. The phrase criticises the adequacy of the metric, not its arithmetic, "
         "which is exactly why the accuracy is the problem rather than the defence."),
),

# ---------------------------------------------------------------- rc18
('rc18', 0): dict(
    options=[
        "the financial value of the objects to the institutions that hold them",
        "what the object is for, and whether that function can be sustained",
        "the legal chain of title, however broken, between the parties",
        "the authority of the modern state over cultural property abroad",
    ],
    answer=1,
    why=("The first and last paragraphs both make this move, and the final paragraph lists the "
         "questions the reframing produces. Legal title is what the author wants to move away from, "
         "since a clean bill of sale settles less than it appears to."),
),
('rc18', 1): dict(
    options=[
        "museums cannot afford to insure or properly to secure their collections",
        "the objects in their collections were often stolen outright from shrines",
        "museums rarely keep adequate records of what their collections contain",
        "an object can be lawfully owned and still used for the wrong purpose",
    ],
    answer=3,
    why=("The passage says 'a legal title, however clean, settles less than it appears to', because "
         "use rather than ownership has become the question. The author notes that chains of title "
         "are broken almost everywhere as a general fact, but does not charge museums with theft "
         "in this argument."),
),
('rc18', 2): dict(
    options=[
        "they may be made to perform a continuity their community has abandoned",
        "they must pay for the packing, insurance and transport of the objects themselves",
        "they must first prove ownership of the objects in a court of law in the country",
        "they must agree to lend the objects back to the museums on request in future",
    ],
    answer=0,
    why=("The passage warns against treating communities as 'obliging collections of the practices "
         "outsiders find most authentic' and calls the requirement 'a new imposition dressed as a "
         "restoration'. The burden is performative, not financial or evidentiary."),
),
('rc18', 3): dict(
    options=[
        "the claim stands, but the question is who decides the use and whom it serves",
        "the claim succeeds automatically, because provenance is no longer relevant at all",
        "the claim fails outright, since the drums' original function will not be resumed",
        "the claim must be settled by producing the original bill of sale signed at the time of taking",
    ],
    answer=0,
    why=("The reframing converts the standoff into answerable questions — who decides the object's "
         "role, and whether return serves the community that made it — rather than a pass or fail "
         "test on original function. The third option turns the reframing into a rule the passage "
         "never gives."),
),
('rc18', 4): dict(
    options=[
        "sympathetic to the claim, but alert to the costs it imposes on claimants",
        "hostile to any restitution of cultural objects to their source communities",
        "dismissive of the communities that make claims on museums' collections",
        "unqualified support for every claim a community brings against a museum",
    ],
    answer=0,
    why=("The passage calls the reframing 'nevertheless worth making' while devoting a whole "
         "paragraph to the new burden it creates for claimants. That is neither dismissal nor "
         "unconditional support, and the costs are named by the author, not by the museums."),
),

# ---------------------------------------------------------------- rc19
('rc19', 0): dict(
    options=[
        "trials should routinely include patients with several conditions at once",
        "randomised trials are too unreliable to guide treatment in practice",
        "the answer is candour about exclusions, in trial and in clinic",
        "subgroup analysis should be abandoned as a method of examining results",
    ],
    answer=2,
    why=("The last paragraph sets out exactly this alternative between two kinds of honesty. The "
         "passage defends the trial method as the most reliable instrument medicine has, which "
         "rules out the second option, while criticising the silent extrapolation of results "
         "obtained under controlled conditions."),
),
('rc19', 1): dict(
    options=[
        "broad trials take far longer to complete than narrow ones do in practice",
        "patients enrolled in broad trials are less likely to comply with the protocol",
        "the more subgroups are tested, the likelier one shows an effect by chance",
        "broad trials cost considerably more to run than narrow trials ever do",
    ],
    answer=2,
    why=("The third paragraph spells out the multiplicity problem: every additional inclusion "
         "criterion multiplies the subgroups to be examined, 'and test enough subgroups and some "
         "will show an effect by chance alone'. A finding of that kind is not evidence about any "
         "particular patient."),
),
('rc19', 2): dict(
    options=[
        "the exclusions are necessary, and the fault is in how results are applied",
        "trials should be designed and conducted in a quite different way altogether",
        "journalists systematically misrepresent what randomised trials actually show",
        "scandals in medicine are exaggerated by the reporters who cover them closely",
    ],
    answer=0,
    why=("The sentence is followed immediately by the methodological justification for exclusions, "
         "and the paragraph then locates the difficulty 'downstream, when an answer obtained under "
         "controlled conditions is applied under uncontrolled ones'. The author is relocating the "
         "fault, not attacking reporting."),
),
('rc19', 3): dict(
    options=[
        "treat the exclusion as an open question and look for evidence on it",
        "apply the drug at a lower dose to patients over the age of seventy-five",
        "assume the effect must be the same, because the mechanism is the same",
        "ignore the guideline entirely and rely on one's own clinical experience",
    ],
    answer=0,
    why=("The passage's prescription is that a clinician 'treats the exclusion as a question rather "
         "than a formality'. The third option is precisely the unargued extrapolation the author "
         "criticises, and the fourth throws away the trial rather than reading its boundary."),
),
('rc19', 4): dict(
    options=[
        "contemptuous of clinicians who rely on their own accumulated experience",
        "convinced that clinicians cannot be helped to read the evidence better",
        "indifferent to how clinicians apply trial results in front of patients",
        "expectant rather than accusatory: the fix is a habit of attention",
    ],
    answer=3,
    why=("The remedy offered — treating the exclusion as a question rather than a formality — is a "
         "practical habit, and the passage praises the care it produces. There is no charge of bad "
         "faith anywhere in the discussion of the clinician's experience."),
),

# ---------------------------------------------------------------- rc20
('rc20', 0): dict(
    options=[
        "usage rules should be abolished in schools and in public examinations altogether",
        "dictionaries are unreliable as guides to what words currently mean in practice",
        "the two views answer different questions, and neither authority settles both",
        "prescriptivism is indefensible and should be dropped from the classroom entirely",
    ],
    answer=2,
    why=("The fourth paragraph states this directly: one position asks what a word has meant and the "
         "other asks who gets to be heard, and the mistake is thinking a single authority could "
         "answer both. The passage takes the prescriptivist objection seriously — 'may be defending "
         "a person's access to an institution' — which rules out the last option."),
),
('rc20', 1): dict(
    options=[
        "the usage changes first, and the entry records rather than authorises it",
        "lexicographers are slow to notice and to record changes in usage as they occur",
        "dictionaries ought to be revised and reissued far more often than they are now",
        "the public misunderstands what lexicographers actually do all day in their work",
    ],
    answer=0,
    why=("The sentence is the punchline of the paragraph's claim that the entry changes once usage "
         "has become common enough. It describes the direction of causation — the dictionary "
         "follows usage — not the speed of the editors who compile it."),
),
('rc20', 2): dict(
    options=[
        "students prefer to be corrected when they make a mistake in their written work",
        "institutions require correct grammar for its own sake, not for reasons of access",
        "the standard is examined and controls access, so calling it optional costs marks",
        "prescriptivists sit on the boards that set and mark the public examinations today",
    ],
    answer=2,
    why=("The paragraph says access to the prestige standard is unevenly distributed and that telling "
         "a student every widely used form is correct is 'unhelpful in a room where marks are being "
         "awarded'. That is an argument about access and consequence, not about tradition."),
),
('rc20', 3): dict(
    options=[
        "the dictionary should be consulted, since it settles the question of usage",
        "the essay should be failed outright, as the usage is not standard English",
        "it cannot be wrong, because a great many educated people write it that way",
        "correct it and explain that examiners expect the form: access, not logic",
    ],
    answer=3,
    why=("The passage's position lets the correction stand while relocating the reason from "
         "correctness to consequence and access. The third option is the permissive misreading the "
         "author criticises, and the first is the dictionary-as-rulebook error the whole passage "
         "sets out to correct."),
),
('rc20', 4): dict(
    options=[
        "refusing to take any position at all on the question of usage raised here",
        "agreeing with the prescriptivists completely and without any real reserve",
        "dismissing the prescriptivists as merely irritating and nothing more than that",
        "conceding personal irritation while granting the argument real force",
    ],
    answer=3,
    why=("The concessive clause concedes temperament while the main clause grants the opposing "
         "argument's merit: the prescriptivist may be defending a person's access to an institution. "
         "It is the same even-handedness that structures the whole passage."),
),

}
