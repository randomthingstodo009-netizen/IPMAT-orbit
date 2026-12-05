# -*- coding: utf-8 -*-
"""Explanations for sets 1-10.

{0}..{3} refer to the sentence at that position in the CORRECT order. The
assembler maps each token to the number the sentence carries on screen, and
probe_parajumbles.py verifies that every quoted attribution matches the
sentence it is attributed to.
"""

WHY = {}

WHY[1] = [
 "'The next laboratory' in {1} is the consequence of the decisions catalogued in {0}, and 'That' in {2} judges the consequence rather than the decisions. 'Fraud is not the interesting explanation' in {3} refuses the reading {2} has left open.",
 "'That is a real function' in {2} concedes the negotiation described in {1} while denying it is a filter, so {2} must follow {1}. {3} reports what the negotiation selects, which {2} has just reframed.",
 "'It is an arithmetic problem' in {1} corrects the filing in {0}, and 'A laboratory that runs ten studies' in {2} answers the charge of dishonesty {1} has made irrelevant. 'The estimate is drawn from a population' in {3} states where the arithmetic lands.",
 "'Not because the plan will be followed' in {1} states what the value in {0} consists of, and 'A researcher can still' in {2} concedes the loophole before pricing it. 'That is the most' in {3} summarises {2}, not {0}.",
 "'The warning concerns' in {1} takes up the warning {0} ends on and names the two questions. 'Journals publish the first' in {3} names the substitution, which needs both answers to exist.",
 "'The performance' in {1} refers back to the calibrated model in {0}. {2} narrows to what is still testable after {1}, and 'that' in {3} points at the structure {2} has just isolated.",
 "'A division of labour is closer' in {1} replaces the description in {0}, so {0} must come first. 'Disagreement at the edges' in {2} follows from that division, and 'it' in {3} is the consensus {2} has just called normal.",
 "'That decision' in {1} can only follow the decision described in {0}. {2} depends on the social account in {1}, and {3} forecloses the natural reading of {2}, so it comes after it.",
 "'The difference' in {1} needs the two readings set out in {0}. {2} describes the compounding {1} has named, and 'that reason' in {3} points back to the mechanism in {2}.",
 "{1} works out the definition {0} has installed, and 'The number in the headline' in {2} collects the decisions {1} has just multiplied. {3} corrects the reading of {2}, so it closes.",
]

WHY[2] = [
 "'It is not a real change in care' in {1} turns on a pronoun that can only be the number in {0}. 'A measure is always cheaper to move' in {2} generalises from the hospital, and {3} draws the paradox {2} sets up.",
 "'Correcting it' in {1} needs the correction named in {0}, and 'the defence' in {2} refers to the whole of {0}-{1}. {3} opens on 'Which', so it cannot precede what it qualifies.",
 "'The redesign' in {1} is the redesign {0} has introduced. 'That reason' in {2} points to the invisibility {1} describes, and {3} draws the regulatory conclusion from {2}.",
 "{1} works out the sorting {0} has stated, and 'That spiral is not a failure of competition' in {2} needs the rising average of {1}. {3} can only answer a spiral that {2} has named.",
 "'What it cannot carry' in {1} continues the compression claim of {0}. 'The silence' in {3} is the silence {2} has named, so {2} must precede it, and {3} balances two cases as the last move.",
 "{1} re-reads the offer behind the gap in {0}. 'The gap records past negotiation' in {2} can only follow that re-reading, and {3} draws a policy consequence from the inseparability {2} has established.",
 "'Not because bankers are wiser' in {1} corrects the defence in {0} without replacing it, so {0} must come first. {2} names the device that {1} has described, and 'It' in {3} is that device.",
 "'That is not a defect' in {1} answers the limitation {0} has conceded. {2} is the instance of diffusion that makes the politics of {3} intelligible, so it sits between them.",
 "'The two properties' in {1} requires a definition to have been given, and 'A public good is hard to exclude' in {2} supplies it, so {2} precedes {1}. {3} generalises the historical point in {0}.",
 "'The ratio that follows' in {1} is the conclusion of {0}, not an independent remark. {2} supplies the unknown that {3} says the confidence is borrowed from.",
]

WHY[3] = [
 "'That is not the editors' failure' in {1} defends the lag {0} describes, and 'An entry can be written only once' in {2} gives the mechanism. 'So the lag is structural' in {3} concludes from {2}.",
 "'Two translators' in {1} follows only from the decision described in {0}. 'The disagreement that follows' in {2} takes the incompatible sentences of {1} as its antecedent, and {3} replies to {2}.",
 "{1} is the instance of length doing work that {0} asserts. 'Each addition to the clause' in {2} needs the clause of {1}, and {3} concedes the possibility only after {2} has priced the redundancy.",
 "'A term of art' in {1} supplies the reason for the precision claim in {0}. {2} generalises to the document, and {3} renames the complaint once {2} has located the outside.",
 "'Calling a market efficient' in {1} instances the decision {0} describes, and 'The argument about the case' in {2} says what that calling has already settled. 'Arguments that disagree about a metaphor' in {3} draws the consequence.",
 "The quoted phrase in {1} is the instance of permitting that {0} has proposed. {2} names the function, and 'Euphemisms survive exposure for that reason' in {3} depends on {2}'s denial of deception.",
 "'it' in {2} can only be the agreement named in {0}-{1}, and {1} is the mechanism behind {0}'s claim. 'So the cost' in {3} totals the harder-to-hold sentence of {2}.",
 "'The features are no more systematic' in {1} needs the pair {0} has set up. {2} is the illustration of the institutional boundary, and {3} generalises it into the closing claim.",
 "{1} is the instance of choosing in {0}, and 'Absence from the record is not evidence' in {2} is about the dictionary record {1} has just described. {3} names the inference that {2} has already refused.",
 "'The two' in {1} counts the arts named in {0}. {2} is the instance of the gap, and 'such speech' in {3} points back to the framing {2} has described, not to {0}.",
]

WHY[4] = [
 "'A task that is automated is first decomposed' in {1} develops the claim in {0} that jobs are the wrong question. {2} reports the divergence the decomposition produces, and {3} closes on the question {2} has opened.",
 "'Applied to everyone in the same way' in {1} spells out what the consistency in {0} consists of, and only then is 'The defence and the objection' in {2} available. {3} describes the result of {2}.",
 "'What matters is control' in {1} replaces the secrecy framing of {0}, so {0} must come first. {2} is the illustration of context, and {3} closes against the framing that {2} has made untenable.",
 "'Interruption can be priced' in {1} is available only because {0} has separated interruption from attention. 'So the design question' in {2} follows from the price, and {3} totals {2}.",
 "'Two users typing the same words' in {1} works out the decision described in {0}. {2} reframes the disagreement in terms {1} has supplied, and {3} explains the intractability {2} has set up.",
 "'A message that cannot be read in transit' in {1} explains the promise-making {0} proposes, and 'The two cannot be separated' in {2} draws the indiscriminate consequence from that reliance. 'The argument against strong encryption' in {3} is the closing criticism of it.",
 "'A prediction can be wrong' in {1} rests on the contrast {0} has drawn between predicting and choosing. 'Neither of those properties shows up' in {2} reports the joint outcome, and {3} draws the evaluation lesson from it.",
 "The manual-and-warranty parallel in {1} needs both documents named in {0}. 'That is why' in {2} refers to the assumption in {1} about acting, and {3} closes by naming what the dispute keeps finding.",
 "'Despite the severity of the eventual failure' in {1} gives the mechanism behind the invisibility in {0}, and 'Maintenance loses that competition' in {2} draws the budgetary consequence. 'The failures are attributed' in {3} says where blame lands.",
 "The cost asymmetry in {1} is the mechanism, and 'Which is why' in {2} takes it as its cause. {3} closes on the identity of the two reasons.",
]

WHY[5] = [
 "'The selection' in {1} can only follow the record-of-selection claim in {0}. 'Clearance and cataloguing follow the same rule' in {2} reports what the selection does to the evidence, and 'So the silence in an archive is data' in {3} concludes from that.",
 "{1} introduces precision as the contrast case, and {2}'s elastic phrase is intelligible only against it. 'The document that lasts' in {3} resolves the comparison {2} has set up.",
 "'A decision that follows no rule' in {1} explains the reviewability claim of {0}. {2} identifies flexibility with unappealability, which {1} has established, and {3} draws the reform consequence from {2}.",
 "'What a town commemorates' in {1} develops the politics-of-the-moment reading in {0}. 'That is why' in {2} refers to the power to choose, and {3} names the object of defence that {2} has made visible.",
 "'A decision that was argued over' in {1} works out the visibility claim in {0}, and 'Contests fill the archive' in {2} reports the result. 'That is an artefact' in {3} corrects the impression {2} creates.",
 "'A government that taxes and registers' in {1} explains the completeness claimed in {0}, and 'The questions were the administration's' in {2} draws the subject-matter consequence. 'Recovering the colonised' in {3} prescribes the method the bias requires.",
 "'A system that breaks in a visible place' in {1} is the mechanism behind the chosen reform in {0}, and 'The quiet failures stand' in {2} generalises it. 'The institution that results' in {3} closes on the record {2} has described.",
 "'The answer is weak' in {1} can only follow the answer offered in {0}. {2} instances the dependence that the distribution claim predicts, and {3} restates the question once the false choice is gone.",
 "'A group that does not appear as a category' in {1} is the mechanism behind the unstable fact in {0}. {2} refuses the error explanation for that undercount, and {3} extends the consequence to comparison over time.",
 "{1} states the dependency behind the ratification claim in {0}, and 'Its authority depends on the custom continuing' in {2} is the thing being ratified. {3} tests {2} in both directions as the closing move.",
]

WHY[6] = [
 "'Call it rent' in {1} names the product {0} has just described, and the line in {2} is the access that rent is a tax on. {3} identifies the two events {2} has shown to be one.",
 "'A height limit' in {1} converts the rule about buildings in {0} into a rule about people. 'Nobody excluded is named' in {2} refers to the households {1} has counted, and {3} closes on the reform that {2} has made pointless.",
 "'The household moving further out' in {1} instances the price {0} has proposed. {2} reports what happens when that price falls, and {3} closes on the budget the spending in {2} implies.",
 "{1} tests the ownership claim in {0} against the cleaning nobody is paid for. 'The equality is formal' in {2} summarises that test, and {3} names what the benches argument is really about once {2} has set formal against real.",
 "'What changes is the price' in {1} corrects the arrival story in {0}. {2} is the consequence that follows from a price moving people, and {3} names the mechanism behind {2}.",
 "'Drivers do not choose' in {1} explains the enforcement {0} asserts. 'A signpost' in {2} depends on drivers reading the road rather than the law, and {3} closes on the two variables {2} has ranked.",
 "{1} works out the conflict {0} has set up between owners and non-owners. 'A debate that repeats' in {2} generalises from that conflict, and {3} names what the repeat is really about.",
 "{1} is the inventory of what has been organised without help, which {0} asks for. 'Clearance destroys more' in {2} draws on the invisibility of those arrangements, and {3} names what the rehousing in {2} cannot carry over.",
 "'A street map showing every tree' in {1} demonstrates the leaving-out in {0} by taking it away. {2} draws the plural consequence, and {3} explains what the argument in {2} is actually about.",
 "'Pensions, debt service and contracts' in {1} instances the obligations {0} has named. 'What remains' in {2} is the residue after {1}, and {3} follows from the smallness {2} has established.",
]

WHY[7] = [
 "'Where the condition is rare' in {1} states the reason the meaning of a positive changes, which {0} has just put in question. {2} contrasts clinic with campaign, and {3} names the variable behind {2}.",
 "'The injection, the white coat' in {1} is the ritual {0} has substituted for belief. {2} follows from the ritual being real, and {3} renames the arm {2} has shown to be receiving something.",
 "{1} draws the rational-and-ruinous structure out of the shared resource in {0}. 'Stewardship gets urged' in {2} is the response to that aggregate, and {3} turns on the appeal {2} has described.",
 "'A name groups a patient' in {1} says what the classification in {0} actually does. {2} is the consequence of partial prediction, and {3} sets out the two things {2} has separated.",
 "'That choice' in {1} can only follow the choosing described in {0}, and 'A drug can succeed on the measure' in {2} concedes both outcomes. 'The trial never tested' in {3} states what that pair shows the trial was really measuring.",
 "'Colleagues who send the difficult cases' in {1} is the referral {0} names, and shows it manufacturing the evidence. {2} generalises to the table, and {3} responds to the ranking {2} has described.",
 "'A symptom a patient cannot name' in {1} explains the uneven noticing {0} has asserted. {2} divides the leaflet using {1}'s quiet record, and {3} draws the inference from that division.",
 "'A large trial of the wrong outcome' in {1} tests the assumption {0} has identified. {2} is the guideline consequence, and {3} separates the two properties {2} has shown to come apart.",
 "'The person is the only instrument' in {1} develops the strange arrangement {0} has named. {2} reports what happens to conditions the instrument cannot reach, and {3} reads the lesson off {2}.",
 "'A patient admitted quickly leaves the queue' in {1} explains how the judgement in {0} produces the wait. {2} is the perverse result of {1}, and {3} closes on the two things {2} has confused.",
]

WHY[8] = [
 "'A witness who lies' in {1} sets up the contrast with the manufactured confession in {0}. {2} draws the regulatory consequence, and {3} states the paradox that {2} rests on.",
 "'Most offences reaching a court' in {1} contradicts the calculating actor assumed in {0}. {2} follows from what is visible at the moment of decision, and {3} draws the policy consequence from {2}.",
 "'The borrowing works' in {1} refers to the loan {0} has described and states its limit. {2} follows from the distributed responsibility {1} has identified, and {3} closes on the design {2} has exposed.",
 "'Twelve people who do not know the precedent' in {1} is the second check {0} has named, and supplies the unappealable acquittal. {2} is its consequence, and {3} prices the trade-off {2} has made visible.",
 "'Discretion is not an exception' in {1} reclassifies the closing device {0} has introduced. {2} reports what happens when it is removed, and {3} restates the demand {2} has made self-defeating.",
 "'The court is asked to believe the account' in {1} works out the inseparability {0} has stated. {2} follows from the contamination, and {3} closes by identifying the scepticism {2} has put to work.",
 "'A firm insured against the loss' in {1} is the weakness {0} has claimed. {2} reports where the doctrine goes instead, and {3} states the rule that {2}'s question implies.",
 "'The value of that arrangement' in {1} names what {0} has just described, and the planning it protects is what makes overturning costly in {2}. {3} says who pays the cost {2} has priced.",
 "'That is not an objection' in {1} answers the concession {0} has made. {2} describes the shape of the argument {1} permits, and {3} draws the abolition consequence from the counting {2} has described.",
 "'Expertise is the qualification' in {1} draws the tension out of the staffing {0} has described. {2} names the result, and {3} closes on the two facts {2} has brought into conflict.",
]

WHY[9] = [
 "'Each actor's contribution' in {1} is the arithmetic {0} has named. 'Moral exhortation fails' in {2} follows from the invisibility, and {3} says why caring was never enough.",
 "'A price low enough' in {1} explains how the criticism in {0} concedes the argument. {2} draws the conclusion {1} has earned, and {3} moves the question on from the price to what the revenue can do.",
 "'A reserve too small' in {1} tests the boundary {0} has drawn. {2} ranks size against number, which {1} has made the relevant comparison, and {3} closes on the claim the map in {0} makes.",
 "'The damage comes from arriving without' in {1} corrects the foreigner description in {0}. 'A native species moved to an island' in {2} is the test case that confirms {1}, and {3} states the category it forces.",
 "'A levee protecting a town' in {1} is the instance of moving the problem downstream that {0} states, and 'Each of those defences is individually justified' in {2} totals the sequence. 'The defence transfers risk' in {3} names what it is doing.",
 "'At the same time the energy saved' in {1} qualifies the solution {0} has proposed by comparing it with production. {2} reports both rates rising, and {3} names the failure of the measure {2} has exposed.",
 "'A plantation replacing an old forest' in {1} works out the two comparisons behind the chosen baseline in {0}. {2} is the reporting consequence, and {3} names what is actually deciding.",
 "'A population that falls below' in {1} defines the withdrawal {0} has proposed as slow. {2} follows from the non-reproducing remainder, and {3} says what the record in {2} can and cannot show.",
 "'The public gives to the panda' in {1} is the naming {0} has described and supplies the contrast with function. {2} follows for funding, and {3} closes on the two things the campaign does measure.",
 "'A city that grows while its storage stays fixed' in {1} instances the decision {0} separated from the deficit, and 'Everyone will call the drought the cause' in {2} says why the error survives. 'Nobody would file a drought as a decision' in {3} reduces the weather to an occasion, so it closes.",
]

WHY[10] = [
 "'The two correlate' in {1} counts the pair {0} has separated. {2} is the failure at the tails {1} has conceded, and {3} names the instrument that cannot distinguish them.",
 "'True, and an admission' in {1} turns the defence in {0} into an admission. {2} is the status effect of that admission, and {3} names the hierarchy {2} has felt.",
 "'The exercise after each section' in {1} explains the dullness {0} has conceded. {2} reports the experience of a reader without a teacher, and {3} closes on the design {2} has exposed.",
 "'A question with one defensible answer' in {1} explains the easiness {0} has described, by contrasting the clerk with the marker. {2} states the tension, and {3} attributes the decline to the side {2} has identified.",
 "'The slowing down costs the employer' in {1} converts the willingness {0} names into an invisible cost, and 'Nobody buys an apprentice' in {2} says what that invisibility produces. 'Training is a commons' in {3} names the structure.",
 "'A child with both' in {1} depends on the two things {0} has listed. {2} draws the widening consequence, and {3} names the measure that would detect {2}.",
 "'Two more students' in {1} works out the attention {0} has distinguished from the number. {2} explains the inconclusive research using {1}'s marking, and {3} closes on the gap {2} has described.",
 "'The table is read as a verdict' in {1} starts the loop from the intake {0} names, and 'A school can improve and fall' in {2} is what the loop produces. 'The ranking is a feedback loop' in {3} names it.",
 "'A student who has memorised the conjugation' in {1} instances the two failure modes {0} proposes. 'The examination and the fluency diverge' in {2} states where the split falls, and 'The syllabus is a map of the exam' in {3} closes on the accuracy of the map.",
 "'A child who has not slept' in {1} instances the physiological reading {0} has put against the moral one. {2} shows the same behaviour under two labels, and {3} closes on the labelling {2} has displayed.",
]
