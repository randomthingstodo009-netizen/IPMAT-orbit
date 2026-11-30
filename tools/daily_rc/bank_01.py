"""Daily RC, passages 1-6.

Original prose written for this course. Each passage is deliberately argued
rather than merely informative: it takes a position, defends it against an
obvious objection, and leaves one inference unstated, which is what the harder
questions ask the student to supply.
"""

PASSAGES = [
    {
        "id": "rc01",
        "topic": "Ecology",
        "title": "The baseline problem",
        "passage": [
            "Conservation biology rests on a deceptively simple idea: before you can say that a species is declining, you must know how many of them there used to be. In practice that knowledge is almost always missing. The great natural-history collections of the nineteenth century were assembled by enthusiasts who shot what they found near roads, ports and colonial hill stations, and their specimens tell us as much about where a naturalist could travel as about where an animal lived. A century of such collecting produced an archive that is superb for studying the history of collecting and nearly useless for establishing a population baseline.",
            "The response of many ecologists has been to abandon history and rely instead on the last few decades of systematic survey. This is defensible when the surveys exist, but it quietly redefines the question. The reference point becomes the moment the counting began, and any decline that had already happened is folded into what we now call normal. A river that lost three quarters of its fish in the 1950s becomes, in the modern literature, a river whose fishery has been stable since 1978. The numbers are correct and the conclusion is false, because the archive was consulted only as far back as it was convenient to consult it.",
            "There is a better route, though it is slower and less satisfying than the clean line of a modern survey: read the old records against the purpose for which they were made. A district gazetteer that complains of falling game rents is not a wildlife census, but the complaint has a direction, and a direction is what a baseline argument needs. So is a colonial officer's exasperated note that elephants no longer come down to a particular ford. Historians have used such material for decades; ecologists have largely ignored it, on the grounds that it is anecdotal, and it is. But an anecdote with a date attached is a data point about direction even when it is worthless as a data point about magnitude.",
            "What this implies is uncomfortable for a discipline that likes its evidence quantitative. It means that the honest description of many historical declines is a range so wide that it embarrasses the tables in which it is published, and that the temptation to narrow that range by assuming a convenient starting year should be resisted rather than thought of as a technical choice. The alternative to a wide range is not precision. It is a narrow range built on a premise nobody has defended."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "Which of the following best states the central argument of the passage?",
                "options": [
                    "Modern ecological surveys are unreliable because they cover too short a period.",
                    "Because true historical baselines are rarely recoverable, ecologists should prefer wide, honest ranges and read old records for direction rather than magnitude.",
                    "Natural-history collections are more valuable than ecologists have been willing to admit.",
                    "Conservation policy should be delayed until population baselines have been established."
                ],
                "answer": 1,
                "why": "The passage moves from a problem (no baseline), to a wrong fix (survey-only), to the author's proposal (wide ranges plus a directional reading of old records). Option 2 carries all three moves; the others take one piece of the argument for the whole."
            },
            {
                "type": "inference",
                "q": "The author's remark that the modern literature describes a river as having had a stable fishery 'since 1978' is best read as an illustration of",
                "options": [
                    "a case in which a survey was technically competent but historically naive.",
                    "the difficulty of counting fish in a large river.",
                    "the claim that fish populations recover quickly once fishing is regulated.",
                    "a rare exception to an otherwise reliable body of data."
                ],
                "answer": 0,
                "why": "The author explicitly grants that 'the numbers are correct'; the fault lies in the start date silently becoming the reference point. That is competence in method combined with a naive historical premise."
            },
            {
                "type": "application",
                "q": "Which of the following would the author most likely regard as a legitimate use of the old record that 'elephants no longer come down to a particular ford'?",
                "options": [
                    "Estimating that the local elephant population has fallen by a specific percentage.",
                    "Establishing that the region once held a larger elephant population than it does now, without saying by how much.",
                    "Dismissing the note as an anecdote and excluding it from the analysis.",
                    "Replacing the district gazetteer with a modern survey of the same ford."
                ],
                "answer": 1,
                "why": "The author's rule is that anecdotes are admissible for direction, not magnitude. Option 1 is the mistake the passage warns against; option 3 is the attitude the author criticises; option 4 simply discards the historical evidence."
            },
            {
                "type": "tone",
                "q": "The author's attitude towards professional ecology can best be described as",
                "options": [
                    "contemptuous of its methods.",
                    "sympathetic to its aims but critical of a habit of mind within it.",
                    "indifferent, since the argument applies equally to history and biology.",
                    "confident that the discipline has already corrected the error described."
                ],
                "answer": 1,
                "why": "The author writes from inside the discipline (\"a discipline that likes its evidence quantitative\") and wants it to do better, not to be abandoned. Contempt is too strong, indifference is contradicted by the argument's urgency, and the final paragraph says the error persists."
            },
            {
                "type": "application",
                "q": "A historian shows that a colonial forest department's records became markedly more optimistic about timber yields in the 1930s. Applying the passage's method, the most defensible conclusion would be that",
                "options": [
                    "the forest was genuinely more productive after 1930.",
                    "the records cannot be used, since they measure revenue rather than trees.",
                    "something changed in the 1930s that bears on the record — whether in the forest or in how it was reported — and the direction of that change is worth pursuing.",
                    "the pre-1930 records should be discarded and a modern survey substituted."
                ],
                "answer": 2,
                "why": "The passage's method asks for direction and forces the reader to keep both explanations open: the change may be in the forest or in the reporting. Option 2 repeats the dismissal the author rejects; options 1 and 4 each collapse the ambiguity the author insists on keeping."
            }
        ]
    },
    {
        "id": "rc02",
        "topic": "Economics",
        "title": "The price of being early",
        "passage": [
            "The received story about innovation is a story about incentives: reward the inventor, and invention follows. It is a good story, and it has the great merit of explaining why firms patent. But it sits awkwardly with the historical record, in which a striking number of important innovations were made by people who could not plausibly have expected to profit from them, and an equally striking number of profitable firms were those that arrived second.",
            "The reason is not mysterious. An innovation has two costs, and only one of them is usually discussed. The first is the cost of having the idea. The second is the cost of proving to everyone else that the idea works — of building the first factory, absorbing the first losses, training the first cohort of workers who will later be poached, and, in the case of a genuinely novel product, teaching customers that they want a thing they have never seen. The second cost is often larger than the first, and it is borne by whoever moves first. The imitator, arriving once the uncertainty has been resolved, pays for the factory but not for the doubt.",
            "This asymmetry is why patents matter in some industries and hardly at all in others. Where the invention is a formula or a molecule, disclosure is cheap to prevent and the patent does real work. Where the invention is a way of organising production — the assembly line, the container ship, the discount store — the innovator's advantage lies in a set of practices that are visible to anyone who visits the plant, and no patent covers the visit. What protects the first mover in those cases is not law but time.",
            "The uncomfortable corollary is that a policy which strengthens intellectual property in general may reduce innovation in exactly the sectors where the second-mover problem is worst. A firm that knows its organisational innovation will be copied within two years has less reason to build the first factory, and the patent it is offered instead protects something it did not invent. Advocates of stronger protection rarely distinguish between the two kinds of innovation, because the distinction does not appear in the models they use: in those models, knowledge is either appropriable or it is not, and the messy middle where most real innovations live is assumed away."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage is primarily concerned with",
                "options": [
                    "arguing that patents do not encourage invention.",
                    "explaining why the first mover often bears costs that the imitator avoids, and what that implies for intellectual-property policy.",
                    "showing that organisational innovations are more valuable than technological ones.",
                    "describing the history of the assembly line and the container ship."
                ],
                "answer": 1,
                "why": "The passage grants that patents work in some sectors and its complaint is more specific than option 1. The assembly line and container ship are examples, not the subject, and there is no ranking of value between innovation types."
            },
            {
                "type": "inference",
                "q": "It can be inferred that the author would consider 'teaching customers that they want a thing they have never seen' to be",
                "options": [
                    "a cost that falls mainly on imitators.",
                    "part of the cost of the idea itself.",
                    "a cost of uncertainty that the first mover pays and the imitator does not.",
                    "an argument in favour of stronger patent protection in all sectors."
                ],
                "answer": 2,
                "why": "The passage lists it among the second costs — proving the idea works — which the last sentence of that paragraph assigns to whoever moves first. It is explicitly not part of the cost of the idea (option 2)."
            },
            {
                "type": "assumption",
                "q": "The argument in the final paragraph depends on which assumption?",
                "options": [
                    "That firms decide whether to innovate partly on the basis of how long they expect an advantage to last.",
                    "That organisational innovations are always more profitable than patented ones.",
                    "That patents are never effective outside the chemical industry.",
                    "That consumers prefer new products to established ones."
                ],
                "answer": 0,
                "why": "The prediction that stronger IP 'may reduce innovation' only follows if the duration of anticipated advantage enters the firm's decision. The other options are stronger claims than the passage makes or are not needed for the inference."
            },
            {
                "type": "application",
                "q": "A government offers a generous patent to a firm that pioneers a new warehouse-picking system which competitors can copy by touring the facility. On the passage's reasoning, this policy is likely to be",
                "options": [
                    "effective, because the patent rewards the pioneer.",
                    "effective, because it removes the imitator's cost advantage.",
                    "misguided, because the protection offered does not address the cost that actually deters the pioneer.",
                    "misguided, because warehouse systems should never be patented."
                ],
                "answer": 2,
                "why": "The mismatch is the point: a patent protects a disclosure the pioneer was not worried about, while the visible organisational practice remains unprotected. Option 4 overstates the passage, which does not say such systems must never be patented."
            },
            {
                "type": "tone",
                "q": "The phrase 'the messy middle where most real innovations live is assumed away' suggests that the author regards economic models of innovation as",
                "options": [
                    "worthless.",
                    "elegant but insufficiently attentive to cases that do not fit their categories.",
                    "biased in favour of large firms.",
                    "the best available guide to policy."
                ],
                "answer": 1,
                "why": "The criticism is of a simplification that hides the interesting cases, not of modelling as such. The passage uses the models' own vocabulary throughout, which is inconsistent with the outright dismissal in option 1."
            }
        ]
    },
    {
        "id": "rc03",
        "topic": "Technology and society",
        "title": "The metric and the mission",
        "passage": [
            "Every large organisation eventually discovers that what it measures becomes what it does. The discovery is usually presented as a problem of gaming — staff hit the target and neglect the purpose — and the remedies proposed are accordingly moral: better culture, clearer values, leaders who 'walk the talk'. These remedies fail more often than they succeed, and they fail for a structural reason. Gaming is not a deviation from measurement; it is what measurement does when the thing measured is cheaper to move than the thing meant.",
            "Consider a hospital that is judged on the time a patient waits before being seen. The metric is not a proxy for good care; it is one component of it, and a cheap one to improve. A hospital can meet the target by hiring triage staff, which is what everyone hopes, or by seeing patients briefly and sending them back to the queue, which improves the number and worsens the care. The second route is not a failure of character. It is the rational response of a manager whose performance, and whose unit's funding, depends on the number.",
            "The standard conclusion is that we should therefore measure everything that matters, so that no dimension can be sacrificed. This is where the reasoning usually goes wrong. Measurement is not free: each indicator consumes the attention of the people who must record it, invites its own form of gaming, and competes with every other indicator for weight in the decision. An organisation with forty metrics has not eliminated distortion; it has spread it thinly and made it harder to see. The plausible outcome is a system in which everybody is busy reporting and nobody is accountable for the whole.",
            "What actually distinguishes organisations that measure well is not the number or even the quality of their indicators but the presence of a person whose judgment is allowed to override them. The metric is treated as evidence rather than as a verdict, and someone with standing is empowered to say that this quarter's excellent number reflects a decision that will be regretted in three years. That arrangement is untidy, it cannot be reduced to a dashboard, and it is precisely what the moral remedies are trying to describe when they talk about culture. The difference is that it names a structure — authority to override — rather than a sentiment."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "Which of the following best captures the author's argument?",
                "options": [
                    "Organisations should abandon performance metrics in favour of professional judgment.",
                    "Because gaming is a structural feature of measurement rather than a moral failing, the remedy is to give someone the authority to override the metric, not to add more metrics.",
                    "Adding more indicators is the most reliable way to prevent distortion.",
                    "Culture is more important than structure in determining how well an organisation performs."
                ],
                "answer": 1,
                "why": "The passage explicitly rejects the culture-versus-structure framing in its last sentence and rejects wholesale abandonment of metrics in its third paragraph. Option 2 keeps both halves of the author's position."
            },
            {
                "type": "inference",
                "q": "The author's example of the hospital is intended mainly to show that",
                "options": [
                    "waiting times are a poor indicator of hospital quality.",
                    "staff in hospitals are overworked.",
                    "gaming arises because the metric is easier to move than the underlying goal, not because managers are dishonest.",
                    "funding should not be linked to performance."
                ],
                "answer": 2,
                "why": "The author says the second route 'is not a failure of character' and is 'the rational response'. The example's function is to relocate the cause from persons to structure."
            },
            {
                "type": "application",
                "q": "A university is ranked on the proportion of graduates who find employment within six months. Which development would the author predict?",
                "options": [
                    "Departments will improve teaching so that graduates are more employable.",
                    "The university will find the cheapest way to raise the number, such as encouraging early job acceptances of any kind.",
                    "The ranking will become meaningless and be abandoned.",
                    "Students will choose subjects with better employment prospects."
                ],
                "answer": 1,
                "why": "This is the hospital pattern applied: the metric is one component of a goal, but a cheap one to move. Option 1 describes the hoped-for outcome, which the passage treats as only one of two possible responses."
            },
            {
                "type": "inference",
                "q": "The phrase 'The metric is treated as evidence rather than as a verdict' implies that in well-measuring organisations",
                "options": [
                    "metrics are ignored when they are inconvenient.",
                    "the number informs a decision that remains open to challenge by someone with the standing to challenge it.",
                    "evidence is collected but never acted upon.",
                    "every indicator carries equal weight."
                ],
                "answer": 1,
                "why": "Evidence informs but does not settle; a verdict does. The author pairs this with 'authority to override', which makes option 1 a misreading — the metric still enters the decision."
            },
            {
                "type": "tone",
                "q": "The author's tone towards the 'moral remedies' is",
                "options": [
                    "admiring but cautious.",
                    "hostile and sarcastic.",
                    "respectful of their intention while doubting their effectiveness.",
                    "neutral and descriptive."
                ],
                "answer": 2,
                "why": "The final sentence says the remedies are 'trying to describe' the right thing — credit for intent — while the body of the passage argues they fail. 'Hostile and sarcastic' overstates; 'neutral' ignores the argument."
            }
        ]
    },
    {
        "id": "rc04",
        "topic": "History",
        "title": "What the archive cannot say",
        "passage": [
            "Historians of the colonial city have long relied on municipal records, and they have long known that those records were produced by the very administration whose failures they describe. The usual defence is that the records are nonetheless usable if read against the grain: the official who complains that a drainage scheme was sabotaged by local resistance has, in the same sentence, told us that there was local resistance, which is precisely the fact his framework denied. This is a genuine method, and it is more rigorous than its critics allow. But it has a limit that is rarely stated.",
            "Reading against the grain recovers the presence of the people the archive ignored; it does not recover their reasoning. If the file says that a contractor's carts were stopped at a crossing, we learn that the crossing mattered to somebody. We do not learn what it meant to them, whether it stood for a claim about access, a dispute over a fee, or simply an old quarrel. The archive records that an event was legible to the state. It records nothing about how the event was legible to the people who made it happen, except insofar as their own understanding was translated into terms the state could process.",
            "The consequence for writing history is more serious than a gap in the evidence. Where the only record is official, the historian is drawn towards explaining actions by their effects on the administration — resistance, obstruction, non-cooperation — because those are the descriptions the archive supplies. A taxonomy of behaviour in the state's own vocabulary then passes for an account of motive. The result reads as if the actors were thinking about the government. Most of the time they were thinking about something else, and we cannot say what.",
            "None of this argues for abandoning the municipal record, which remains the densest source we have for a period that produced little else. It argues for a discipline about what such a source can be asked to support. The archive is excellent evidence for what the state could see, believed, and was willing to write down. It is weak evidence for what anybody intended. The historian who keeps those two claims apart will write a thinner book than the one who does not, and a more honest one."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central claim is that",
                "options": [
                    "colonial municipal records are too compromised to be of use to historians.",
                    "reading against the grain recovers the fact of resistance but not the reasoning behind it, and historians must be disciplined about which of these a source can support.",
                    "historians of the colonial city have ignored local sources.",
                    "motive is permanently inaccessible to historical inquiry."
                ],
                "answer": 1,
                "why": "The author explicitly defends the method and the archive, so options 1 and 3 misstate the position. Option 4 is too absolute: the claim is about what this particular kind of archive can support."
            },
            {
                "type": "inference",
                "q": "The example of the carts stopped at a crossing serves to illustrate",
                "options": [
                    "the unreliability of contractors' testimony.",
                    "that the archive can establish that an event happened and that it mattered, without establishing what it meant to those involved.",
                    "the frequency of disputes over fees in colonial cities.",
                    "that local resistance was usually successful."
                ],
                "answer": 1,
                "why": "The author lists three incompatible meanings the crossing might have had and concludes the archive cannot choose between them. That is the fact/meaning distinction, stated directly in the following sentence."
            },
            {
                "type": "inference",
                "q": "'A taxonomy of behaviour in the state's own vocabulary then passes for an account of motive.' The author is warning against",
                "options": [
                    "using too many categories in historical description.",
                    "mistaking the categories through which an administration classified actions for the intentions of the people who acted.",
                    "the use of official documents in any form.",
                    "writing history in technical language."
                ],
                "answer": 1,
                "why": "The complaint is about a substitution: the state's labels (resistance, obstruction) are explanations of what the state encountered, not of what actors wanted. Options 1 and 4 fasten on incidental words ('taxonomy', 'vocabulary')."
            },
            {
                "type": "tone",
                "q": "The closing sentence — 'a thinner book ... and a more honest one' — conveys",
                "options": [
                    "regret that rigorous history must be less interesting.",
                    "acceptance that the honest account will be less complete, offered as a virtue rather than a loss.",
                    "a warning that historians write too much.",
                    "approval of short books over long ones."
                ],
                "answer": 1,
                "why": "The pairing sets a cost ('thinner') directly against a gain ('more honest') and the sentence's final position weights the gain. It is not regret, since the author has argued for the trade throughout."
            },
            {
                "type": "application",
                "q": "A historian finds a police report noting that a crowd dispersed quietly when a particular officer arrived. Following the passage's discipline, the most defensible inference is that",
                "options": [
                    "the crowd was peaceful and had no grievance.",
                    "the officer was respected in the neighbourhood.",
                    "the report establishes how the dispersal was visible to the police, and any claim about the crowd's intentions would need independent evidence.",
                    "the report should be discarded as self-serving."
                ],
                "answer": 2,
                "why": "Options 1 and 2 read motive straight off the official description — exactly the error the passage identifies. Option 3 applies the rule: the source supports what the state could see, and motive needs other evidence."
            }
        ]
    },
    {
        "id": "rc05",
        "topic": "Science and philosophy",
        "title": "Theories that will not die",
        "passage": [
            "It is a commonplace that science proceeds by refutation: a theory is proposed, an observation contradicts it, and the theory is discarded. Philosophers have spent a century pointing out that this is not how it works — that theories are rarely abandoned the moment they meet a difficulty, and that scientists are right not to abandon them, since almost every productive theory has spent time in conflict with some observation. The interesting question is therefore not why scientists tolerate anomalies but why some anomalies eventually kill a theory while others are absorbed for decades without damage.",
            "One answer is that a theory is never tested alone. It is tested together with a body of assumptions about instruments, about the reliability of the observer, and about which auxiliary hypotheses may be trusted. When a prediction fails there is always a choice about where to place the blame, and the choice is not arbitrary: it is guided by which adjustment would cost the least elsewhere in the network of beliefs. A theory survives an anomaly when some cheap adjustment is available. It dies when the only surviving adjustments are increasingly expensive — not when the anomaly is largest, but when the price of explaining it away has risen past the price of starting again.",
            "This account makes the death of a theory look like a matter of accounting, and in an important sense it is. But two qualifications are needed. The first is that cost is not measured in a single currency: an adjustment that saves an experiment may cost a research programme its prestige, or cost a scientist the coherence of a lifetime's work, and these prices are not comparable in any obvious way. The second is that the accounting is done by people who are inside the network being repriced, and who therefore find some adjustments invisible. A generation that has never used any other instrument may not experience recalibrating it as a cost at all.",
            "The upshot is neither the triumphalist picture of science as a machine for eliminating error nor the cynic's picture of it as a social club with laboratories. It is a picture of a community doing an accounting it cannot fully see, with prices it cannot fully compare, and nonetheless arriving at conclusions that are more reliable than any individual's because the accounting is done in public and errors have to be defended."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage argues that a scientific theory is abandoned when",
                "options": [
                    "an observation contradicts its predictions.",
                    "the cumulative cost of the adjustments needed to accommodate anomalies exceeds the cost of replacing the theory.",
                    "the scientific community loses confidence in its proponents.",
                    "a better theory has been formally proposed."
                ],
                "answer": 1,
                "why": "The second paragraph states the thesis explicitly: 'not when the anomaly is largest, but when the price of explaining it away has risen past the price of starting again'. Option 1 is the view the passage rejects."
            },
            {
                "type": "inference",
                "q": "The statement that 'a theory is never tested alone' implies that",
                "options": [
                    "experiments are of little value in science.",
                    "a failed prediction can always be attributed to something other than the theory itself.",
                    "theories cannot be compared with one another.",
                    "instruments are more reliable than theories."
                ],
                "answer": 1,
                "why": "The passage says the theory is tested with auxiliary assumptions, so blame is always allocable elsewhere. It does not follow that experiments are worthless (option 1) — the author calls the resulting conclusions more reliable, not less."
            },
            {
                "type": "inference",
                "q": "The 'generation that has never used any other instrument' is mentioned to make the point that",
                "options": [
                    "older scientists are better at evaluating evidence.",
                    "some costs are invisible to the people doing the accounting, because they depend on what those people take for granted.",
                    "instruments should be replaced more often.",
                    "scientific generations disagree about everything."
                ],
                "answer": 1,
                "why": "The example illustrates the second qualification: the accounting is done by insiders, so some adjustments do not register as costs at all. The point is about invisibility, not about age or disagreement."
            },
            {
                "type": "tone",
                "q": "The final paragraph's attitude towards science is best described as",
                "options": [
                    "unqualified admiration.",
                    "sober confidence resting on the public and adversarial character of the process rather than on its purity.",
                    "disillusioned scepticism.",
                    "indifference between the triumphalist and cynical views."
                ],
                "answer": 1,
                "why": "The author rejects both extremes but still concludes that the community's conclusions are 'more reliable than any individual's'. That is confidence with a stated limitation, not admiration or scepticism."
            },
            {
                "type": "application",
                "q": "A physics group's anomaly can be explained either by revising a minor calibration assumption, or by revising the theory's core. On the passage's account, what would we expect to happen first?",
                "options": [
                    "The core is revised immediately, since anomalies are serious.",
                    "The campaign will be abandoned as unscientific.",
                    "The calibration will be revised first, because it costs less elsewhere in the network of beliefs.",
                    "Both will be revised simultaneously."
                ],
                "answer": 2,
                "why": "The passage's rule is that a theory survives while a cheap adjustment is available, and the choice is guided by which change costs least elsewhere. That predicts the calibration route first."
            }
        ]
    },
    {
        "id": "rc06",
        "topic": "Language and culture",
        "title": "The vanishing word",
        "passage": [
            "Every few years a language is declared dead, and every few years the declaration is disputed. The dispute is not usually about facts. It is about what counts as a language, and behind that about what a community is being asked to accept when it accepts the label. Linguists who work with the last fluent speakers of a language often find themselves in an awkward position: the urgency that funds their work depends on the language being endangered, while the communities they work with may reasonably object to being told that their speech is a remnant.",
            "The conventional measure is transmission. A language lives if children learn it at home. By that measure the numbers are grim and the trend is clear, and there is little to argue about. But transmission is a measure of a particular kind of continuity, and it is not the only kind. There are communities in which the everyday language has shifted within two generations while a ceremonial register, a corpus of songs, and a set of names for land and season have been maintained with great care. By the transmission measure this is loss. By any measure of what the community says it values, something has been kept.",
            "The temptation is to declare that both are right — that the language is 'partly' alive — and this is worse than either view. A category that admits every case stops doing any work. If a language is alive whenever any of its elements survive, then almost no language has ever died, and the documentation projects that depend on the category lose their justification. If it is alive only when children speak it, then a community's most deliberate act of preservation is invisible to the discipline studying it.",
            "The way out is not to split the difference but to be explicit about which question is being asked. There is a demographic question — how many people use this language, for what, and with whom — and there is a question about what a community holds to be constitutive of itself. The first question has answers that can be counted and compared, and should be counted and compared. The second cannot be settled by outsiders at all, and the discipline's habit of settling it by counting is the habit that produces both the false urgency and the legitimate resentment."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The author's main point is that",
                "options": [
                    "the transmission measure should be discarded.",
                    "the question of whether a language is alive is really two different questions, and counting answers only the demographic one.",
                    "endangered-language documentation projects should be defunded.",
                    "communities should decide what counts as a language."
                ],
                "answer": 1,
                "why": "The author keeps the demographic measure ('should be counted and compared') and separates it from a question outsiders cannot settle. Option 1 and 3 misstate that; option 4 is close but too narrow, since the author also insists the demographic question remains the discipline's business."
            },
            {
                "type": "inference",
                "q": "The author calls the position that a language is 'partly' alive 'worse than either view' because",
                "options": [
                    "it is factually inaccurate.",
                    "it dissolves the category, leaving it unable to distinguish the cases it was invented to distinguish.",
                    "it is offensive to communities.",
                    "it is favoured by funding agencies."
                ],
                "answer": 1,
                "why": "The reason given is that 'a category that admits every case stops doing any work', followed by the consequence that almost no language would ever have died. The objection is to the collapse of the distinction, not to the facts."
            },
            {
                "type": "inference",
                "q": "The 'awkward position' of linguists in the first paragraph arises because",
                "options": [
                    "they cannot agree on how many speakers remain.",
                    "the urgency that supports their work requires a judgement about a community that the community may reject.",
                    "communities refuse to cooperate with researchers.",
                    "their funding comes from governments."
                ],
                "answer": 1,
                "why": "The funding depends on 'endangered', and the label carries an implicit judgement the community may reasonably resent. Options 1 and 2 introduce difficulties the passage does not mention."
            },
            {
                "type": "application",
                "q": "A community has stopped using its ancestral language at home but maintains an annual cycle of songs and a complete vocabulary of seasonal plants, taught formally to adolescents. Which response is most consistent with the passage?",
                "options": [
                    "The language is dead, because transmission has ceased.",
                    "The language is alive, because the songs survive.",
                    "Demographically the everyday language has been lost, and separately the community maintains something it considers constitutive; both statements should be reported, and the second not adjudicated by outsiders.",
                    "The case shows that the transmission measure is useless."
                ],
                "answer": 2,
                "why": "This is the passage's own solution applied: answer the countable question, report the community's own claim without settling it. Option 3 repeats the 'partly alive' collapse; option 4 attacks a measure the author retains."
            },
            {
                "type": "tone",
                "q": "The author's attitude towards the discipline of linguistics is",
                "options": [
                    "defensive.",
                    "critical of a habit while regarding its central measure as valid.",
                    "wholly dismissive.",
                    "uninterested."
                ],
                "answer": 1,
                "why": "The critique targets 'the discipline's habit of settling it by counting', while the transmission measure is affirmed as something that 'should be counted and compared'. That is a targeted criticism, not a rejection."
            }
        ]
    }
]
