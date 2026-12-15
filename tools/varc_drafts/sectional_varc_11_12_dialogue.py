"""Reviewable authoring: dialogue authoring: six conversational items per draft paper."""
SETS = [
{
 'id':'varc11-dialogue',
 'title':'The library counter',
 'passage':'''HOST: A town wants to close its least-used library counter and put the money into a larger central branch. The count is simple: the central branch lends more books each week. Is the proposed change justified?

GUEST: The count establishes how many loans were made, not how many people could reach the central branch if their counter closed. It is relevant evidence, but it does not answer that second question.

HOST: Surely a book lent at the central branch does the same job as a book lent locally. Why should the journey matter to a budget decision?

GUEST: If the only purpose of the budget were to maximise loans by people who can travel, it might not matter. But the town also says it wants access for people who cannot easily make that journey. Once that aim is accepted, the journey is part of the service rather than an inconvenience outside it.

HOST: But the council cannot spend the same money twice. Keeping the counter might mean buying fewer books for the central branch.

GUEST: That trade-off is real, and I would not remove cost from the decision. My point is that a total loan count records one side more readily than the other. A resident who cannot reach either service will not appear as a borrower at either desk.

HOST: Are you saying that a small counter must stay open even when almost nobody uses it?

GUEST: No. Low use still asks for an explanation. The counter might be open at the wrong hours; alternatively, few residents might need it. We should not protect it regardless of what we learn. But neither can the loan count by itself tell those explanations apart.

HOST: What would you measure before deciding?

GUEST: I would compare travel time and opening hours with observed use, and ask residents who do not borrow what prevents them. A survey alone would not settle whether a counter is worth its cost: it would add evidence about access to the count we already have. The council would still have to decide how much weight to give each aim.''',
 'questions':[
 ("The guest's initial response treats the loan count as", ["relevant to use but insufficient to establish access after a closure.","irrelevant because central branches are always more expensive to operate.","proof that the local counter serves only people who can already travel.","a complete measure once the town's population has been held constant."],0,"It is relevant evidence, but it does not answer that second question.","The distinction is between observed lending and the ability to reach an alternative. Neither a universal cost comparison nor a conclusion about the counter's users follows; the count alone is explicitly incomplete."),
 ("The guest calls the journey 'part of the service' because", ["the town aims to serve people who cannot easily travel.","every reader values distance above the collection.","the central branch is certain to lend fewer books after the counter closes.","the loan count records how long each borrower spends travelling to a branch."],0,"Once that aim is accepted, the journey is part of the service", "The claim is conditional on the stated access aim. It does not rank every reader's preferences, forecast the central branch's loans or say that the count already measures travel."),
 ("The host's question about a counter where almost nobody borrows chiefly", ["tests whether the guest would preserve every counter.","shows residents have already been surveyed.","accepts the guest's recommendation and supplies its budget calculation.","suggests that the town's stated access aim should replace all other aims."],0,"Are you saying that a small counter must stay open even when almost nobody uses it?", "The host presses for an extreme implication; the guest rejects it. No survey or calculation has been reported, and the host does not propose replacing all aims."),
 ("Which statement would the guest be most likely to accept?", ["A low count may have different explanations and policy implications.","Low counts show that hours are the problem.","A resident survey determines the relative weight of cost and access without a council decision.","Any counter with fewer loans than the central branch necessarily fails its purpose."],0,"The counter might be open at the wrong hours; alternatively, few residents might need it.","The guest names two explanations for the same count. She neither chooses one without further evidence nor allows the survey to decide the council's weighting; low relative lending alone is not decisive."),
 ("The proposed survey is limited in the guest's account because it", ["adds evidence without resolving the weighting of the council's aims.","asks only current borrowers about access.","can reveal travel times only after the counter has already been closed permanently.","must replace the existing loan figures before any comparison can be made."],0,"The council would still have to decide how much weight to give each aim.","The guest says the survey adds evidence and leaves a value-weighting decision. She proposes asking non-borrowers, not only borrowers, and neither requires closure first nor discards the count."),
 ("What does the guest propose asking residents who do not borrow?", ["What prevents them from borrowing from the library.", "Whether they approve of every council budget decision.", "How many books the central branch lends in a week.", "Why the central branch has already been closed."],0,"ask residents who do not borrow what prevents them", "The guest wants information about barriers faced by non-borrowers. She does not seek general approval of the budget, ask them to supply the known loan count, or say that the central branch has closed."),
 ]
},
{
 'id':'varc12-dialogue',
 'title':'A forecast in public',
 'passage':'''HOST: A city posts a single number for tomorrow's chance of rain. Some forecasters want to show a range as well. Wouldn't a range just make the public less certain about what to do?

GUEST: It could, if it is displayed without explaining what varies. But a single number can also conceal a disagreement between forecasts. The question is whether knowing about that disagreement changes a decision, not whether one display looks simpler.

HOST: A commuter deciding whether to carry an umbrella may have no interest in disagreement between models. Why burden that commuter with it?

GUEST: For that choice, an extra figure may not help. But a school planning an outdoor event has a different cost of being wrong. A display could offer the headline number first and give the range with a short explanation for those who need it.

HOST: So the more information a display offers, the better the decision?

GUEST: Not automatically. A range is useful only if it conveys a distinction that matters and the audience can interpret it. If users mistake the range for the hours during which rain is expected, it may make them worse informed than the single figure would.

HOST: What if the forecasts disagree only a little?

GUEST: Then the range may add little for either decision, especially if it distracts from information users need more urgently. The presence of disagreement is a reason to consider displaying it, not a rule that every difference must appear on the main screen.

HOST: Would you then test whether people remember the range after seeing it?

GUEST: I would test interpretation before memory. Ask people what the range means, and present decisions with different costs of a wrong forecast. Remembering a number is not the same as using it correctly. Even a well-understood display will not eliminate uncertainty about tomorrow's weather.''',
 'questions':[
 ("The guest's main position is that a range should be judged by", ["whether it conveys useful uncertainty that people understand.","whether it is always remembered more accurately.","whether it eliminates disagreement between the models that produced the forecasts.","whether it gives all audiences the same instruction regardless of their situation."],0,"A range is useful only if it conveys a distinction that matters and the audience can interpret it.","The guest ties usefulness to relevance and interpretation. She does not claim perfect memory, elimination of disagreement, or a uniform decision for audiences with different costs."),
 ("Why does the guest contrast the commuter and the school?", ["To show that the value of detail can depend on the cost of error.","To argue that commuters need no forecast.","To establish that schools possess more accurate forecasting models than commuters.","To prove that outdoor events cannot proceed whenever any forecast predicts rain."],0,"a school planning an outdoor event has a different cost of being wrong", "The contrast concerns the decision's stakes, not the identity or forecasting equipment of its maker. The guest does not prescribe a blanket rule for commuters or outdoor events."),
 ("The guest's response to 'the more information ... the better' is best characterised as", ["a qualification: added information can be misinterpreted.","an endorsement: longer displays are inherently clearer.","a reversal: fewer figures are preferable regardless of the decision at stake.","an evasion: the guest declines to discuss how a range could affect users."],0,"If users mistake the range for the hours during which rain is expected", "The example supplies a particular failure of interpretation, qualifying the general claim. The guest does not endorse length, prefer fewer figures in all cases or avoid the issue."),
 ("Which result would most directly support the guest's proposed test?", ["People who recall the range often misinterpret it when making choices.","People invariably remember a range longer.","The school already owns umbrellas and has enough room to store them indoors.","Two forecasts agree exactly for one particular day in the following month."],0,"Remembering a number is not the same as using it correctly.","Successful recall paired with incorrect interpretation illustrates why a memory test alone is inadequate. Superior memory alone, stored umbrellas and one later agreement do not establish the distinction."),
 ("The guest suggests placing the headline before the range in order to", ["retain a simple headline while offering optional detail.","ensure users ignore every correct range.","show that a range is a forecast of the hours rather than the chance of rain.","avoid explaining differences between forecasts to any member of the public."],0,"offer the headline number first and give the range with a short explanation", "The proposal combines an accessible headline with optional explained detail. It does not rely on a wrong headline, endorse the mistaken hours interpretation or withhold explanation."),
 ("Which observation would most weaken the guest's concern about a poorly explained range?", ["Users consistently interpret the range correctly without an explanation.","A school and a commuter face different costs.","Several forecasting models give different probabilities for rain on some days.","A single number occupies less space on a screen than a number accompanied by a range."],0,"If users mistake the range for the hours during which rain is expected", "Reliable correct interpretation without an explanation would weaken that particular concern. Different costs, model disagreement and screen space do not show that users understand the range."),
 ]
}]
