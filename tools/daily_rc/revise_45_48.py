# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc45-rc48.

Same repair as the earlier revise_* modules: the key was authored as a full
clause carrying the argument and the distractors as fragments, so the key was
almost always the longest option. Only the option sets and explanations change
here. Passages, questions, question types, answer positions and the correct
answer's meaning are untouched.

Applied by tools/daily_rc/assemble.py, keyed by (passage id, question index).
"""

REVISIONS = {

# ---------------------------------------------------------------- rc45
('rc45', 0): dict(
    options=[
        "the quality of theoretical debate between the leading figures",
        "the genius of the individual scientists and their insight",
        "how instruments fix what can be asked and therefore argued",
        "the publication record of a period and its citation patterns",
    ],
    answer=2,
    why=("The second paragraph states the mechanism — resolution determines which questions are well "
         "formed — and the fourth says this 'relocates the explanation of change'. The passage "
         "explicitly warns against the language of genius, so that option is what it rejects."),
),
('rc45', 1): dict(
    options=[
        "Copernicus turned out to be right about the arrangement of the heavens",
        "optics was the leading science of the century that followed it",
        "instruments mainly confirm the theories that already exist",
        "an instrument can make available what a field then argues about",
    ],
    answer=3,
    why=("The passage says the telescope 'did not merely confirm a cosmology' and that the availability "
         "of those observations 'determined what the following century argued about'. The third "
         "option is precisely the view the example is introduced to correct."),
),
('rc45', 2): dict(
    options=[
        "the point could not be framed in their instruments vocabulary",
        "the point they are accused of missing was not yet true of the world",
        "they lacked the intelligence to see a point obvious to others",
        "they were not interested in the question and had no reason to ask",
    ],
    answer=0,
    why=("The preceding sentence makes exactly this claim: a question cannot be posed in the vocabulary "
         "the instrument supplies. The passage's point is about the conditions of statement, not "
         "about the intelligence or interests of the people involved."),
),
('rc45', 3): dict(
    options=[
        "the new technique was biased towards the answer that it produced",
        "the dispute was never really about evidence but about prestige",
        "the dispute could not be settled until the instrument changed",
        "the earlier scientists were incompetent at designing experiments",
    ],
    answer=2,
    why=("The passage's point is that a field with 'excellent minds and poor instruments will produce "
         "elegant arguments that cannot be settled'. The last option is the reading the passage "
         "attributes to historians who read only the published arguments."),
),
('rc45', 4): dict(
    options=[
        "dismissive of all individual achievement and of scientific genius",
        "deflationary, treating genius-talk as a description of outcomes",
        "uncertain, since the passage offers no view about the matter",
        "admiring of the great scientists who produced the instruments",
    ],
    answer=1,
    why=("The passage says genius 'is usually a description of an outcome rather than of a cause'. That "
         "is a warning about explanatory language, not a denial that individuals matter, and it is "
         "offered with confidence rather than uncertainty."),
),

# ---------------------------------------------------------------- rc46
('rc46', 0): dict(
    options=[
        "it leaves no event that a budget document can show at all",
        "prevention costs more than response does, so it is cut first",
        "officials do not understand what its benefits actually are",
        "the public opposes spending on works that it cannot see",
    ],
    answer=0,
    why=("The second paragraph states the mechanism: prevention produces an absence of events, and an "
         "absence cannot be attributed. The fourth describes the remedies as attempts to create "
         "visibility. The passage says 'everyone involved agrees that it would be cheaper', which "
         "rules out the cost and comprehension explanations."),
),
('rc46', 1): dict(
    options=[
"how response competes with prevention for the exact same money",
        "how incompetent officials are at protecting a maintenance budget",
        "how much better forecasting could have prevented the flooding",
        "how expensive a single flood is to a city and its departments"
    ],
    answer=0,
    why=("The third paragraph describes exactly this competition: when the response budget is exhausted "
         "the money is found and taken from what is available, which is often the preventive "
         "programme. It then links the neglected maintenance to the next flood."),
),
('rc46', 2): dict(
    options=[
        "officials are dishonest about the true state of the drainage system",
        "the absence of maintenance leaves no record, the flood a cause",
        "weather is becoming more extreme and more unusual from year to year",
        "the records of maintenance are destroyed in the flooding itself",
    ],
    answer=1,
    why=("This follows the passage's logic about unattributable absences: the missing maintenance is "
         "invisible, and the visible event attracts an obvious visible explanation. It is a structural "
         "point, not a charge of dishonesty."),
),
('rc46', 3): dict(
    options=[
        "a public campaign about the risks of flooding in the city this year",
        "a ring-fenced maintenance fund and a published condition audit",
        "a larger emergency response budget and more trained response teams",
        "reorganising the department so that a single office handles both duties",
    ],
    answer=1,
    why=("Both are the passage's own remedies for creating artificial visibility and for preventing "
         "raiding: ring-fenced funds and audits that require a department to report the condition of "
         "its assets. A larger response budget feeds the competitor that displaces prevention."),
),
('rc46', 4): dict(
    options=[
        "the view that these remedies are inadequate, not worth the trouble",
        "a qualified endorsement of the remedies, not a dismissal of them",
        "indifference to policy and to the officials who set the annual budget",
        "a belief that the underlying problem has now been solved in practice",
    ],
    answer=1,
    why=("The passage concedes that 'none of these solves the underlying problem' and then "
         "characterises them as efforts to make the invisible act visible enough to be defended. That "
         "is a qualified endorsement, not a dismissal and not a claim that the problem is solved."),
),

# ---------------------------------------------------------------- rc47
('rc47', 0): dict(
    options=[
        "transparency and interpretivism both fail, leaving only scope",
        "ethnography should publish its field notes alongside the account",
        "participation is a flawed method that ought to be abandoned",
        "ethnography has no method at all and cannot claim authority",
    ],
    answer=0,
    why=("The first three paragraphs set out the two responses and their costs, and the fourth states "
         "what remains: a discipline about the scope of a claim. The passage presents transparency and "
         "interpretivism as imperfect responses, and it denies that the discipline has no method — "
         "that is the consequence interpretivism would have."),
),
('rc47', 1): dict(
    options=[
        "participants may object to having their words published in an archive",
        "preparing and publishing an archive of notes is expensive to do",
        "field notes are unreliable records of what actually happened",
        "the synthesis persuades, so raw notes may weaken the account",
    ],
    answer=3,
    why=("The passage says 'A pile of notes is not an account' and that a reader given both may find the "
         "notes less convincing than the book. The cost is rhetorical, not financial or evidential."),
),
('rc47', 2): dict(
    options=[
        "interpretations are unreliable and disagree with one another",
        "all accounts become equal, so residence beats nothing",
        "it is dishonest to present an interpretation as evidence",
        "it requires more fieldwork than the discipline can afford",
    ],
    answer=1,
    why=("The passage says the reader would have 'no reason to prefer the one produced by a year of "
         "residence over the one produced by a week of reading'. That is the collapse of the method's "
         "justification, not a point about the reliability of individual interpretations."),
),
('rc47', 3): dict(
    options=[
        "the year spent in the village was too short to observe enough",
        "risk is not a valid topic for ethnographic investigation",
        "the claim moves from one site to a whole category of places",
        "the village was not representative of coastal communities",
    ],
    answer=2,
    why=("This is the passage's own distinction between a report of a particular encounter and a "
         "general claim about a people. The objection is to the scope of the claim, not to the length "
         "of the stay or to the representativeness of the site."),
),
('rc47', 4): dict(
    options=[
        "valuing honesty over rhetorical neatness in the writing",
        "doubting whether the distinction actually matters in practice",
        "criticising ethnographers harshly for violating their rhetoric",
        "preferring tidier arguments even at some cost to accuracy",
    ],
    answer=0,
    why=("The clause asks for the distinction to be kept 'even when' it makes the argument less tidy, "
         "which places honesty above presentation. The passage criticises the discipline's rhetoric, "
         "not individuals, and it treats the distinction as one that matters."),
),

# ---------------------------------------------------------------- rc48
('rc48', 0): dict(
    options=[
        "prefer adjustable designs and a periodic review of standards",
        "always build to the highest estimate of future sea level available",
        "abandon fixed design specifications and standards entirely for now",
        "wait until the climate forecasts are good enough to be relied on",
    ],
    answer=0,
    why=("The second paragraph recommends structures that can be raised or abandoned cheaply, and the "
         "fourth recommends a rule tying the standard to a review. The passage says the uncertainty "
         "'is not a reason to delay', which rules out waiting, and it does not propose abandoning "
         "specifications."),
),
('rc48', 1): dict(
    options=[
        "it is always cheaper over the whole life of the development to build",
        "the value is in responding to information that does not yet exist",
        "it avoids every risk that a fixed development would otherwise carry",
        "it appeals to planners who like to keep all their future options open",
    ],
    answer=1,
    why=("The passage contrasts the option with the benefit column, which is a claim about what the "
         "standard accounting format can represent: a value that depends on information not yet "
         "available. It does not claim that flexibility avoids all risk or is always cheaper."),
),
('rc48', 2): dict(
    options=[
        "the public distrusts the forecasts that the standards are based on",
        "a low estimate is cheap now and its failure comes later",
        "politicians prefer cheap options for reasons of their own advantage",
        "engineers recommend low standards because they are cautious",
    ],
    answer=1,
    why=("The third paragraph sets the deferred and unprovable benefit of a high standard against its "
         "immediate cost, and notes that the failure falls on the people living behind the wall in "
         "fifty years. That is the asymmetry of political time, not a preference for cheapness."),
),
('rc48', 3): dict(
    options=[
        "a standard with a recorded rationale and a statutory review date",
        "a fixed standard based on the median of all the current forecasts",
        "a standard set by whichever design happens to be cheapest to build",
        "no standard at all until the forecasts improve substantially",
    ],
    answer=0,
    why=("The passage's institutional innovation is precisely 'a rule that ties the standard to a "
         "review', with the reasons for the current choice recorded, so the choice is re-examined and "
         "the reasoning is available to the people who live with it."),
),
('rc48', 4): dict(
    options=[
        "a technical claim about how the climate models are constructed",
        "a prediction that the defences will fail within the coming century",
        "the concluding diagnosis, turning attention to decision rules",
        "a complaint about the conduct of the institutions doing the work",
    ],
    answer=2,
    why=("The sentence follows the two benefits of a review rule and reframes where the deepest "
         "uncertainty sits: not the climate but the decisions of institutions. It directs attention "
         "rather than accusing anyone or forecasting failure."),
),

}
