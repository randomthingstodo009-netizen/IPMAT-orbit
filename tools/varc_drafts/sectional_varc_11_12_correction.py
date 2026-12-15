"""Reviewable authoring: sentence-correction drafts; the first option is the proposed key.

Each set asks for the grammatically correct sentence that preserves the stated
meaning. Choices and explanations should be reviewed when edited.
"""
ITEMS = {
 11:[
 ("Choose the sentence that correctly conveys that neither the editor nor the reviewers were willing to endorse the claim without more evidence.",
 ["Neither the editor nor the reviewers were willing to endorse the claim without further evidence.","Neither the editor nor the reviewers was willing to endorse the claim without further evidence.","Neither the editor nor the reviewers were willing to endorse the claim without further evidences.","Neither the editor nor the reviewers was willing to endorse the claim without further evidences."],
 "In standard agreement with neither...nor, the verb agrees with the nearer plural subject 'reviewers'. 'Evidence' is uncountable in this use."),
 ("Choose the sentence that says the archivist, not the letters, was opening the cupboard when the letters fell.",
 ["While opening the cupboard, the archivist saw the letters fall to the floor.","While opening the cupboard, the letters fell to the floor in front of the archivist.","While opening the cupboard, the fall of the letters surprised the archivist.","While opening the cupboard, the floor was covered by letters before the archivist."],
 "The opening phrase attaches to the subject of the main clause. Only the keyed sentence makes the archivist the person opening the cupboard."),
 ("Choose the sentence that correctly states that the number of completed applications, rather than the applications themselves, has risen.",
 ["The number of completed applications has risen since the form was simplified.","The number of completed applications have risen since the form was simplified.","The number of completed applications have rose since the form was simplified.","The number of completed applications has rose since the form was simplified."],
 "The subject is singular 'number', so it takes 'has'; the past participle following 'has' is 'risen'."),
 ("Choose the sentence that correctly places the announcement immediately after the meeting ended.",
 ["No sooner had the meeting ended than the chair announced the decision.","No sooner had the meeting ended when the chair announced the decision.","No sooner the meeting had ended than the chair announced the decision.","No sooner had the meeting ended then the chair announced the decision."],
 "Initial 'No sooner' takes inversion ('had the meeting ended') and pairs with 'than', not 'when' or 'then'."),
 ("Choose the sentence that presents both comparing costs and examining access as tasks required by the report.",
 ["The report recommends not only comparing costs but also examining access.","The report recommends not only to compare costs but also examining access.","The report recommends not only comparing costs but also to examining access.","The report recommends not only compare costs but also examining access."],
 "The two actions governed by 'recommends' are parallel gerunds: 'comparing' and 'examining'. The alternatives mismatch the verb forms or misuse 'to'."),
 ],
 12:[
 ("Choose the sentence that correctly states a past counterfactual: the letter was not sent, so it did not arrive by Friday.",
 ["Had the letter been sent on Monday, it would have arrived by Friday.","Had the letter been sent on Monday, it will arrive by Friday.","Had the letter been sent on Monday, it would arrive by Friday last week.","Had the letter sent on Monday, it would have arrived by Friday."],
 "The inverted past-perfect condition 'Had the letter been sent' pairs with 'would have arrived' for the specified unreal past result."),
 ("Choose the sentence that correctly says the engineer discovered the defect only after inspecting the bridge.",
 ["Only after inspecting the bridge did the engineer discover the defect.","Only after inspecting the bridge the engineer did discover the defect.","Only after inspected the bridge did the engineer discover the defect.","Only after inspecting the bridge did the engineer discovered the defect."],
 "The initial restrictive phrase requires subject–auxiliary inversion ('did the engineer discover'). After 'did' the main verb is the base form."),
 ("Choose the sentence comparing the current report's account with the earlier report's account, not with the report itself.",
 ["The current report gives a more detailed account of the trial than that in the earlier report.","The current report gives a more detailed account of the trial than the earlier report is.","The current report gives a more detailed account of the trial than those in the earlier report.","The current report gives a more detailed account of the trial than the earlier report's accounts are."],
 "'That' substitutes for the singular 'account', making the intended comparison explicit. The alternatives compare an account with a report, use a plural substitute, or create a mismatched comparison."),
 ("Choose the sentence correctly stating that every one of the three proposals has a separate budget.",
 ["Each of the three proposals has a separate budget.","Each of the three proposals have a separate budget.","Each of the three proposals have a separate budgets.","Each of the three proposals has a separate budgets."],
 "The subject 'Each' is singular, so 'has' is required; 'a separate budget' is singular as well."),
 ("Choose the sentence that correctly contrasts the team's preparation with its failure to finish on time.",
 ["Despite having prepared carefully, the team did not finish on time.","Despite it had prepared carefully, the team did not finish on time.","Despite having prepared carefully, but the team did not finish on time.","Despite the team prepared carefully, it did not finish on time."],
 "'Despite' can introduce the gerund phrase 'having prepared carefully'; it does not take the finite clauses shown or combine with a second 'but' in that construction."),
 ]}
assert len(ITEMS[11]) == len(ITEMS[12]) == 5
