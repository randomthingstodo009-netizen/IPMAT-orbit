"""Daily RC, passages 55-60."""

PASSAGES = [
    {
        "id": "rc55",
        "topic": "Philosophy of science",
        "title": "The model and the world",
        "passage": [
            "A climate model is a set of equations that cannot be solved exactly, evaluated on a grid whose cells are larger than a city, with parameters that describe processes too small to resolve and are tuned to reproduce what is known. None of this is a secret and all of it is used in public argument as though it were a confession. The model is not the world. It is an instrument, and the question is not whether it is accurate but what it is accurate for.",
            "The distinction that matters is between a model used to forecast and a model used to understand. A forecast model is judged by how well its predictions hold, and its internals are of interest only insofar as they affect the output. An understanding model is judged by whether its structure represents the mechanisms that are actually doing the work, and it may be a poor forecaster and still be informative, or a good forecaster for reasons that have nothing to do with the mechanism it claims to describe. The same code can be used in both ways, which is why arguments about models talk past each other so reliably.",
            "Tuning is where the confusion concentrates. Adjusting a parameter so that the model reproduces a known observation is a legitimate practice and it is also a way of encoding an assumption that cannot be tested, because the data that would test it were used to set it. This does not make the model worthless; it makes its performance on the tuned quantity uninformative. A model tuned to match the twentieth century's temperature record is evidence about the twenty-first only to the extent that the physics generating that record is the same physics, which is a claim about structure rather than about fit.",
            "The public argument would improve if the question were asked in the right form. Not 'is the model right' — no model is right — but 'what would this model get wrong if its central structural assumption were false, and how would we know'. That question can be answered, at least in part, by people who know the internals, and it is the question that a serious account of uncertainty is actually asking. The version that reaches the newspapers is usually a dispute about a number, which is the one form the question takes that the model cannot answer."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that",
                "options": [
                    "climate models are unreliable.",
                    "models should be assessed by what they are accurate for, and the useful public question is what they would get wrong under a false structural assumption.",
                    "tuning invalidates a model.",
                    "models should not be used for forecasting."
                ],
                "answer": 1,
                "why": "The first paragraph sets the frame and the fourth states the right question. The passage calls tuning 'legitimate' and models 'instruments', so it neither condemns them nor forbids forecasting."
            },
            {
                "type": "inference",
                "q": "A model can be 'a good forecaster for reasons that have nothing to do with the mechanism it claims to describe' because",
                "options": [
                    "forecasting is easier than understanding.",
                    "predictive accuracy does not establish that the internal structure corresponds to the processes at work.",
                    "models are deliberately misleading.",
                    "mechanisms are unknowable."
                ],
                "answer": 1,
                "why": "The passage distinguishes judging by output from judging by structure. Good fit is compatible with a wrong structure, which is the whole point of separating the two uses."
            },
            {
                "type": "inference",
                "q": "Tuning makes a model's performance on the tuned quantity uninformative because",
                "options": [
                    "the data are unreliable.",
                    "the data used to set the parameter cannot also be used to test it.",
                    "tuning is dishonest.",
                    "parameters are arbitrary."
                ],
                "answer": 1,
                "why": "The passage says tuning encodes 'an assumption that cannot be tested, because the data that would test it were used to set it'. This is a claim about what information the fit carries."
            },
            {
                "type": "application",
                "q": "A journalist asks a modeller whether the model is 'right'. Following the passage, the better question is",
                "options": [
                    "how many grid cells the model has.",
                    "what the model would predict if its central assumption were wrong, and whether observations could distinguish that case.",
                    "whether the model has been peer reviewed.",
                    "how the parameters were tuned."
                ],
                "answer": 1,
                "why": "This is the passage's recommended form of the question. Option 4 is relevant, but tuning is discussed as a source of confusion rather than as the question that resolves it."
            },
            {
                "type": "tone",
                "q": "The phrase 'used in public argument as though it were a confession' is",
                "options": [
                    "an accusation of concealment.",
                    "a criticism of how model limitations are treated in debate.",
                    "a defence of the models.",
                    "a technical aside."
                ],
                "answer": 1,
                "why": "The passage follows by saying 'None of this is a secret', so it is not accusing anyone of hiding anything. The criticism is of the rhetorical use made of known limitations."
            }
        ]
    },
    {
        "id": "rc56",
        "topic": "Inequality",
        "title": "Measuring the gap",
        "passage": [
            "Inequality is measured with a small number of statistics, and each of them answers a different question while being reported as though it answered the same one. The Gini coefficient summarises the whole distribution in a single number and is therefore sensitive to changes in the middle. The ratio of the top decile to the bottom decile says nothing about the middle and a great deal about the tails. The share of income going to the top one per cent is a statement about a very small group and has become the most reported of the three, for reasons that are about its clarity rather than its completeness.",
            "The differences matter for policy because different instruments move different statistics. A transfer to the poorest households will move the decile ratio sharply and the top share not at all. A tax on the highest incomes will do the reverse. A change in the wage structure of the middle will move the Gini and leave both tails roughly where they were. Two governments can therefore both claim to have reduced inequality while doing entirely different things, and both claims can be true of the statistic they chose.",
            "There is a further complication that the statistics conceal by construction. Income measured in a year is not the same as resources available over a lifetime, and a country with high annual inequality and high mobility is a different place from one with the same annual inequality and none. Mobility is much harder to measure, because it requires panel data following the same households for decades, and the countries that most need the measurement are often the ones least able to fund it. The available comparisons are therefore between annual snapshots, which is a comparison of the wrong object.",
            "None of this is an argument against measurement. It is an argument for a discipline in reporting: a claim about inequality should say which statistic produced it and what that statistic is blind to. The version that appears in a headline is usually a number without either, and the number is treated as a fact about a society rather than as an answer to a narrow question about a distribution. A statistic that is not accompanied by its own limits is not a simplification. It is a different claim."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that",
                "options": [
                    "inequality cannot be measured.",
                    "different statistics answer different questions, so a claim about inequality must state its statistic and what it cannot see.",
                    "the top-one-per-cent share is the best measure.",
                    "mobility is more important than inequality."
                ],
                "answer": 1,
                "why": "The final paragraph states the discipline required. The passage says 'None of this is an argument against measurement', ruling out option 1, and criticises the prominence of the top share rather than endorsing it."
            },
            {
                "type": "inference",
                "q": "Two governments can both truthfully claim to have reduced inequality because",
                "options": [
                    "statistics can be manipulated.",
                    "each may have moved a different statistic, and each statistic registers a different part of the distribution.",
                    "inequality fell in both countries.",
                    "the public does not understand the measures."
                ],
                "answer": 1,
                "why": "The second paragraph gives three instruments and their differing effects, then says 'both claims can be true of the statistic they chose'. The point is measure-dependence, not manipulation."
            },
            {
                "type": "inference",
                "q": "Comparing annual snapshots is 'a comparison of the wrong object' because",
                "options": [
                    "annual data are inaccurate.",
                    "what matters is resources over a lifetime and the mobility between positions, which annual income does not capture.",
                    "different countries use different currencies.",
                    "inequality changes too fast."
                ],
                "answer": 1,
                "why": "The third paragraph distinguishes annual income inequality from lifetime resources and mobility, and says mobility requires panel data that is usually unavailable."
            },
            {
                "type": "application",
                "q": "A headline reads: 'Inequality has risen, new figures show.' Following the passage, the essential missing information is",
                "options": [
                    "the size of the increase.",
                    "which statistic was used, over what period, and what that statistic does not capture.",
                    "the government in office.",
                    "the source of the data."
                ],
                "answer": 1,
                "why": "The passage's proposed discipline is to state the statistic and its blind spots. For a claim about change, the period is part of the same discipline."
            },
            {
                "type": "tone",
                "q": "The final sentence — 'It is a different claim' — is",
                "options": [
                    "an accusation of dishonesty.",
                    "a precise charge that an unqualified number asserts more than the measurement supports.",
                    "a defence of headlines.",
                    "a technical quibble."
                ],
                "answer": 1,
                "why": "The sentence distinguishes a simplification from a claim of a different kind. It is about what the number asserts, not about the motives of those reporting it."
            }
        ]
    },
    {
        "id": "rc57",
        "topic": "Cultural policy",
        "title": "The museum of everything",
        "passage": [
            "A universal museum is an institution that collects the world and displays it to a public that did not make it. The idea has been attacked on the grounds that such collections were assembled under conditions that the word 'acquired' conceals, and the attack is often justified. It has also been defended on the grounds that a single building in which a visitor can see the art of five continents is a specific good that no arrangement of national collections reproduces. Both claims are true and they do not engage each other.",
            "The defence that the universal museum offers is usually educational: juxtaposition produces insight, and insight requires scale. This is a real argument and it is usually made badly, because the insight is asserted rather than demonstrated. A visitor who walks from an Assyrian relief to a Benin bronze learns something, and what they learn depends heavily on how the labels are written and on whether the museum has thought about the sequence. Juxtaposition is not self-executing. It is a curatorial act, and a museum can juxtapose two objects for a century without producing the comparison it claims to be making.",
            "The uncomfortable point is that the argument for scale is an argument for a particular kind of institution rather than for the particular institutions that exist. If juxtaposition is the good, then the good could be produced by a museum that borrows rather than owns, and there are such institutions. What the universal museum offers that a borrowing institution does not is permanence and the ability to plan a display decades ahead, which is a genuine advantage and is also a description of the advantage that ownership confers. The educational argument and the property argument turn out to be the same argument, which is why the debate is so often immovable.",
            "The way out is not to resolve it but to be specific about what a given museum is doing. A museum that says plainly that it holds these objects because it acquired them in a period when acquisition was unequal, and that its current purpose is to make them available and to fund the institutions from which they came, is making a defensible case. It is a smaller case than the claim to be a universal institution, and it is one that a critic can engage with, which the larger claim is not."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that",
                "options": [
                    "universal museums should return their collections.",
                    "the educational and property arguments for the universal museum are the same argument, and a narrower, specific case is more defensible than the claim to universality.",
                    "juxtaposition produces no insight.",
                    "national collections are superior."
                ],
                "answer": 1,
                "why": "The third paragraph identifies the convergence and the fourth the smaller case. The passage says juxtaposition produces insight only when it is a deliberate curatorial act — 'not self-executing' — rather than denying it entirely."
            },
            {
                "type": "inference",
                "q": "The two claims about universal museums 'do not engage each other' because",
                "options": [
                    "one is about justice in acquisition and the other about a good produced by scale, and neither addresses the other's ground.",
                    "one is false.",
                    "they come from different disciplines.",
                    "they concern different museums."
                ],
                "answer": 0,
                "why": "The attack concerns how collections were assembled; the defence concerns a benefit of having them together. They are about different things, which is why the passage says both are true."
            },
            {
                "type": "inference",
                "q": "'The educational argument and the property argument turn out to be the same argument' means that",
                "options": [
                    "education requires ownership.",
                    "the distinctive good claimed for the universal museum — permanence and long-horizon planning — is precisely what ownership provides.",
                    "property should be abolished.",
                    "borrowing institutions cannot educate."
                ],
                "answer": 1,
                "why": "The paragraph says what the universal museum offers beyond borrowing is 'permanence and the ability to plan a display decades ahead', which it calls 'a description of the advantage that ownership confers'."
            },
            {
                "type": "application",
                "q": "A museum publishes a statement: it holds objects acquired in an unequal period, will keep them available, and will fund institutions in their places of origin. Following the passage, this is",
                "options": [
                    "an inadequate response, since it does not return the objects.",
                    "a defensible and specific case of the kind the passage recommends, which a critic can engage with.",
                    "the same as claiming to be a universal institution.",
                    "an admission that should end the debate."
                ],
                "answer": 1,
                "why": "The final paragraph describes exactly this combination of candour, availability and funding as 'a defensible case' and 'smaller' than the universal claim."
            },
            {
                "type": "tone",
                "q": "The passage's attitude to the universal museum is",
                "options": [
                    "hostile.",
                    "critical of the grand justification while leaving room for a narrower, honest one.",
                    "wholly approving.",
                    "indifferent."
                ],
                "answer": 1,
                "why": "The passage grants the attack 'is often justified' and grants the educational good, then rejects the large claim in favour of a specific one. That is neither hostility nor approval."
            }
        ]
    },
    {
        "id": "rc58",
        "topic": "Work and time",
        "title": "The hours that were saved",
        "passage": [
            "The prediction that machines would shorten the working week has been made for a century and a half, and the outcome has been different in a way that is instructive. Hours did fall, steeply, for about a hundred years, and then they stopped falling in most rich countries around the 1980s. What happened after that was not a return of long hours but a change in what the gains from productivity were spent on: more consumption, more services, and a rising share of household income going to things that had no equivalent fifty years earlier.",
            "The explanation usually offered is preference, and there is something in it. People who are richer can buy more, and many of them want to. But preference has to be expressed through an institution, and the institution that determines hours is the employment contract, which in most places is written in units of a standard week. A worker who would prefer four days to five can rarely buy the fifth day back at the marginal rate, because the contract does not offer it, and the employer's fixed costs make the transaction unattractive even when both parties would gain.",
            "This is a case where the constraint is not the technology and not the wage but the menu of contracts available. A firm that hires only full-time and part-time workers at fixed hours does not offer the trade that a shorter week would require. Where the trade is offered, in professions with high autonomy and in a few national labour markets, it is taken up by a substantial minority, which is evidence about the demand that the menu usually conceals.",
            "There is a distributional point that the productivity story usually omits, and it explains who the extra consumption has benefited. The gains from a century of rising output were, for most of that century, shared in a way that let hours fall: a worker who produced more could take part of the gain in time because the wage was rising roughly with productivity and the contract's standard week was renegotiated periodically. When wages stop rising in step with output, the choice between more income and more time is no longer available to most workers, because there is no more income to trade and the hours are the employer's to set.",
            "The policy implication is modest and it is not about mandating a shorter week, which would impose a single point on a distribution of preferences. It is about making the trade available: a right to request reduced hours with a duty on the employer to consider it, and a benefit system that does not penalise the arrangement for the worker. Whether people then choose shorter hours is a question that can be answered by observation. Whether they can choose at all is a question about the contract, and that one has an answer available today."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that the failure of hours to keep falling is best explained by",
                "options": [
                    "a change in worker preferences.",
                    "the menu of employment contracts, which rarely offers the trade a shorter week would require.",
                    "the cost of technology.",
                    "falling wages."
                ],
                "answer": 1,
                "why": "The second and third paragraphs locate the constraint in contracts rather than preferences. The passage grants preference 'has something in it' but says it must be expressed through an institution."
            },
            {
                "type": "inference",
                "q": "The claim that the fifth day cannot be 'bought back at the marginal rate' implies that",
                "options": [
                    "wages are too low.",
                    "there is no contract under which a worker can trade income for a day of time on those terms.",
                    "employers are unreasonable.",
                    "workers do not want the trade."
                ],
                "answer": 1,
                "why": "The passage says 'the contract does not offer it'. The obstacle is the absence of the arrangement, not the price or the employer's character."
            },
            {
                "type": "inference",
                "q": "Take-up by 'a substantial minority' where the trade is offered is evidence about",
                "options": [
                    "the popularity of part-time work.",
                    "demand for shorter hours that the standard menu conceals.",
                    "the productivity of professionals.",
                    "national labour market efficiency."
                ],
                "answer": 1,
                "why": "The passage calls it 'evidence about the demand that the menu usually conceals'. The point is what the take-up reveals about preferences that cannot otherwise be observed."
            },
            {
                "type": "application",
                "q": "A government wants to enable shorter working weeks. Following the passage, the best measure is",
                "options": [
                    "a statutory four-day week for all employees.",
                    "a right to request reduced hours with an employer duty to consider it, plus benefits that do not penalise the arrangement.",
                    "a subsidy to firms that offer part-time work.",
                    "no action, since preferences will determine outcomes."
                ],
                "answer": 1,
                "why": "This is the passage's proposal. Option 1 is explicitly rejected as imposing a single point on a distribution of preferences; option 4 ignores the contractual constraint."
            },
            {
                "type": "tone",
                "q": "The final sentence's contrast between 'can be answered by observation' and 'has an answer available today' is",
                "options": [
                    "a demand for more research.",
                    "a pointed distinction between an empirical question and one that is already settled.",
                    "an attack on workers.",
                    "a technical aside."
                ],
                "answer": 1,
                "why": "The pair separates what would need to be observed (whether people choose shorter hours) from what is already known (whether they can choose). The point is to direct action to the settled question."
            }
        ]
    },
    {
        "id": "rc59",
        "topic": "International relations",
        "title": "The treaty that binds the willing",
        "passage": [
            "An international agreement has no police force behind it, and the standard question about any such agreement is therefore why states comply. The usual answers are interest and reputation: a state complies because the agreement is broadly in its interest, or because the cost of being seen to break it exceeds the gain. Neither answer explains the agreements that matter most, which are the ones that require a state to do something contrary to its short-term interest in order to serve a common purpose it cannot enforce.",
            "The literature offers a third mechanism that is less discussed in public and more persuasive in the seminar room: compliance is produced not by enforcement but by domestic politics. A treaty changes the position of actors inside a state. A ministry that can point to an international commitment gains leverage against a finance ministry. An industry that has invested in compliance gains an interest in the rules being enforced on its competitors. The agreement does not police the state. It changes the balance of forces within it, and the balance does the work.",
            "This mechanism has a consequence that is uncomfortable for the design of treaties. If compliance runs through domestic actors, then a treaty's effectiveness depends on whether it creates or strengthens such actors in each signatory. A commitment with no domestic constituency is a promise to a secretariat. A commitment that creates one — a reporting obligation that a ministry owns, a standard that an industry has adopted — is a different instrument entirely, and its strength lies in the politics of the signatory rather than in the text.",
            "There is a counter-argument that deserves stating, because it marks the limit of the domestic mechanism. A government that has signed a commitment and then changed its mind can often be held only by the domestic actors the commitment created, and those actors can be removed, defunded or reorganised by the same government. The mechanism is therefore strongest where the domestic constituency has independent standing — a court with jurisdiction, an industry with sunk costs, a legislature with a committee — and weakest where the constituency is a unit of the executive that created it. This is not a reason to abandon the approach. It is a reason to notice that the design of a treaty is a design of domestic institutions, and that those institutions are exactly what a future government will be tempted to alter.",
            "The practical implication is that negotiation should attend to the domestic machinery as closely as to the obligations. This is unglamorous work: which ministry will own the report, what the industry's compliance cost will be, whether a court can be given jurisdiction that a domestic litigant could use. It is also the part of a treaty that is least visible at a signing ceremony, and the part that determines whether the ceremony was worth holding."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that treaty compliance is best explained by",
                "options": [
                    "enforcement by an international body.",
                    "changes the treaty produces in the balance of domestic actors, which then have reasons to enforce it.",
                    "reputation alone.",
                    "the short-term interest of states."
                ],
                "answer": 1,
                "why": "The second paragraph states the mechanism and the third draws out its design implication. Enforcement is what the passage says does not exist; interest and reputation are the answers it finds insufficient."
            },
            {
                "type": "inference",
                "q": "A ministry gaining leverage against a finance ministry illustrates that",
                "options": [
                    "finance ministries oppose treaties.",
                    "an international commitment can be a resource in a domestic bureaucratic argument.",
                    "ministries compete for power.",
                    "treaties are domestic instruments."
                ],
                "answer": 1,
                "why": "The passage describes this as an example of the agreement changing 'the position of actors inside a state'. That is the mechanism, not a general claim about bureaucratic rivalry."
            },
            {
                "type": "inference",
                "q": "A commitment with 'no domestic constituency' is 'a promise to a secretariat' because",
                "options": [
                    "secretariats are powerless.",
                    "no actor inside the state has an interest in its fulfilment, so nothing drives compliance.",
                    "it is written in unclear language.",
                    "it has no enforcement mechanism."
                ],
                "answer": 1,
                "why": "The claim follows from the mechanism: compliance runs through domestic actors, so their absence leaves only the text and the promise."
            },
            {
                "type": "application",
                "q": "Negotiators can include either a reporting obligation owned by a specific ministry or a general statement of intent. Following the passage, the stronger choice is",
                "options": [
                    "the general statement, since it is more flexible.",
                    "the reporting obligation, because it creates a domestic actor with an interest in compliance.",
                    "neither, since treaties are unenforceable.",
                    "both, since they are equivalent."
                ],
                "answer": 1,
                "why": "The passage explicitly names 'a reporting obligation that a ministry owns' as the kind of commitment that creates a constituency."
            },
            {
                "type": "tone",
                "q": "The phrase 'the part that determines whether the ceremony was worth holding' is",
                "options": [
                    "cynical about diplomacy.",
                    "a dry revaluation of what matters in a treaty, away from the visible event.",
                    "a demand to cancel ceremonies.",
                    "a technical observation."
                ],
                "answer": 1,
                "why": "The clause contrasts the visible signing with the invisible machinery and asserts the latter's importance. It revalues without mocking the event."
            }
        ]
    },
    {
        "id": "rc60",
        "topic": "Attention and reading",
        "title": "The pace of the sentence",
        "passage": [
            "Reading at speed is a skill that is taught, praised and measured, and the thing it measures is not comprehension. A reader who moves quickly through a text can report its topics and its conclusion, and can miss the qualification on which the conclusion depends. The distinction is between knowing what a text says and knowing what it does, and speed favours the first because topic and conclusion are signposted while qualification is carried in the syntax.",
            "A difficult sentence is usually difficult for a reason that is structural rather than lexical. It holds a subordinate clause in suspension while the main assertion arrives at the end, or it places a concession before the claim it concedes, so that the reader must hold two positions at once. Holding two positions is work, and it is the work that comprehension consists of. A reader who resolves the difficulty by extracting the main claim and dropping the concession has read the sentence and not understood it, and no amount of vocabulary will fix that.",
            "This has a consequence for how reading is taught and tested, and it is not the consequence that the curriculum usually draws. A comprehension test that asks for the main idea rewards the extractor, because the main idea is what a summary preserves. A test that asks whether the author would accept a particular restatement rewards the reader who held the concession, because the restatement is designed to fail if the qualification has been lost. The two tests measure different things, and the second one is harder to mark, which is a familiar reason for it to be rarer.",
            "The claim can be tested against the experience of rereading, which is the one case where the reader knows the outcome in advance. A second reading of a difficult paragraph is almost always faster and almost always produces a different understanding, not because the words have become familiar but because the structure is now available to be held. The work the first reading did was the construction of that structure, and its cost is what a speed measure records without crediting. A reader who never did the work has nothing to return to, which is why rapid reading of difficult prose leaves so little behind.",
            "None of this is an argument against reading quickly, which is indispensable for finding out whether a text is worth reading slowly. It is an argument about what speed is for, and about the mistake of treating comprehension as a rate. A rate is a property of a process. Understanding is a property of an outcome, and the two are related only through the quantity of work that the process performs on the material. A reader who arrives at the end quickly has usually done less work, which is not the same as having needed less."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that",
                "options": [
                    "reading quickly is harmful.",
                    "comprehension is the work of holding qualifications alongside claims, so it cannot be measured as a rate.",
                    "vocabulary is unimportant.",
                    "comprehension tests should be abolished."
                ],
                "answer": 1,
                "why": "The third and fourth paragraphs carry this. The passage says speed is 'indispensable' for triage, ruling out option 1, and does not dismiss vocabulary — it says vocabulary will not fix the structural problem."
            },
            {
                "type": "inference",
                "q": "Speed favours knowing what a text says over what it does because",
                "options": [
                    "topics are hard to find.",
                    "topic and conclusion are signposted, while qualification is carried in the syntax and requires holding structure in mind.",
                    "conclusions are usually wrong.",
                    "readers are careless."
                ],
                "answer": 1,
                "why": "The first paragraph states exactly this contrast between signposted elements and syntax-borne qualification."
            },
            {
                "type": "inference",
                "q": "A reader who drops the concession has 'read the sentence and not understood it' because",
                "options": [
                    "the concession is the main point.",
                    "the meaning consists in the relation between the claim and its qualification, which extraction destroys.",
                    "the sentence was too long.",
                    "the vocabulary was unfamiliar."
                ],
                "answer": 1,
                "why": "The passage says holding two positions at once 'is the work that comprehension consists of'. Removing one leaves an assertion the author did not make."
            },
            {
                "type": "application",
                "q": "A test asks: 'Would the author accept this restatement?' rather than 'What is the main idea?' Following the passage, this test",
                "options": [
                    "is easier to mark.",
                    "rewards the reader who retained the qualification, because the restatement fails if it is lost.",
                    "measures reading speed.",
                    "is unfair to fast readers."
                ],
                "answer": 1,
                "why": "The passage says such a test 'rewards the reader who held the concession' and is 'harder to mark', which is offered as the reason it is rarer."
            },
            {
                "type": "tone",
                "q": "The final sentence — 'which is not the same as having needed less' — is",
                "options": [
                    "a complaint about readers.",
                    "a precise corrective to the inference that fast comprehension implies less work.",
                    "a defence of slow reading as a virtue.",
                    "a technical remark about measurement."
                ],
                "answer": 1,
                "why": "The clause separates two explanations for speed — doing less work versus needing less — and insists they differ. It corrects an inference rather than praising slowness."
            }
        ]
    }
]
