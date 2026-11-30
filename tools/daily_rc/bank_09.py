"""Daily RC, passages 49-54."""

PASSAGES = [
    {
        "id": "rc49",
        "topic": "Corporate governance",
        "title": "The board's information problem",
        "passage": [
            "The theory of the board of directors is that it monitors management on behalf of shareholders, and the theory assumes that monitoring is a matter of will. A board that fails is presumed to have been captured, lazy or conflicted. In most failures the board had the will and lacked the information, and the information problem is structural rather than accidental. A board meets for a few days a year, and everything it knows about the company arrives through the management it is supposed to be overseeing.",
            "This is a filer's problem, not a liar's. A chief executive who reports the issues they consider material is behaving correctly, and the judgement about what is material is theirs. A board receiving a well-organised set of papers on the topics management has selected cannot tell whether the selection was complete. The absence of a topic from the agenda is indistinguishable from the absence of a problem, and the board has no instrument for distinguishing them.",
            "The countermeasures that work are all attempts to create an information channel that management does not control. Site visits by board members who talk to staff without the executive present. A whistleblowing route that reports to a committee rather than to a line manager. An internal audit function with a reporting line to the board rather than to the finance director. Each is resented, because each implies that the executive's account is not sufficient, and each is defended on the grounds that it is a check rather than an accusation.",
            "There is a related failure that is even harder to design against, because it is produced by the very virtue of a good board. A board whose members trust the executive, and who have been chosen partly for their ability to work with that executive, will read ambiguous papers sympathetically. Sympathy is not capture. It is the disposition that makes a board useful in ordinary times, and it is precisely the disposition that makes an early warning legible as a routine matter. The composition that makes a board effective in a calm year is not the composition that will catch a problem in a bad one, and no charter can specify both at once.",
            "The interesting finding from the cases where boards did act early is that the channel rarely produced a new fact. It produced an old fact in a form the board could use. The subsidiary's losses were in the consolidated accounts; what the site visit supplied was the board's ability to ask about them in a room where the answer had to be given by someone who had no interest in the framing. Information that everyone possesses and nobody can act on is not information in the sense the board needs, and the reforms that matter are the ones that change who has to answer, not what is written down."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that board failures are primarily",
                "options": [
                    "failures of will or independence.",
                    "information problems: the board receives what management selects, and the countermeasures that work create channels outside that selection.",
                    "caused by dishonest executives.",
                    "a result of boards meeting too often."
                ],
                "answer": 1,
                "why": "The first paragraph states the thesis and the second explicitly calls it 'a filer's problem, not a liar's'. Options 1 and 3 are the explanations the passage sets aside."
            },
            {
                "type": "inference",
                "q": "The absence of a topic from the agenda being 'indistinguishable from the absence of a problem' means that",
                "options": [
                    "agendas are poorly drafted.",
                    "the board cannot tell whether a quiet item is quiet because nothing is wrong or because nothing was reported.",
                    "problems are rare.",
                    "management never reports problems."
                ],
                "answer": 1,
                "why": "The sentence states the epistemic difficulty: two different states of the world look identical through the papers. The cause is the selection, not the drafting."
            },
            {
                "type": "inference",
                "q": "The channels described are resented because",
                "options": [
                    "they cost money.",
                    "they imply the executive's account is insufficient, which is a challenge to the executive's standing.",
                    "they slow down decisions.",
                    "staff dislike them."
                ],
                "answer": 1,
                "why": "The passage says each 'implies that the executive's account is not sufficient' and notes they are defended as 'a check rather than an accusation' — a defence against exactly that implication."
            },
            {
                "type": "inference",
                "q": "The finding that channels produced 'an old fact in a form the board could use' suggests",
                "options": [
                    "boards need more data.",
                    "the value of an information channel can lie in changing who must answer, not in disclosing something new.",
                    "site visits are the best reform.",
                    "consolidated accounts are misleading."
                ],
                "answer": 1,
                "why": "The passage's closing sentence makes this point directly: 'the reforms that matter are the ones that change who has to answer, not what is written down'."
            },
            {
                "type": "tone",
                "q": "Calling the problem 'a filer's problem, not a liar's' is",
                "options": [
                    "a defence of executives.",
                    "a deliberate relocation of the problem from character to structure.",
                    "an accusation of dishonesty.",
                    "a legal distinction."
                ],
                "answer": 1,
                "why": "The phrase is the passage's pivot: an executive reporting what they consider material 'is behaving correctly', so the fault lies in the structure of what reaches the board."
            }
        ]
    },
    {
        "id": "rc50",
        "topic": "Language technology",
        "title": "Fluency and understanding",
        "passage": [
            "A system that produces fluent text invites an inference that fluency is evidence of understanding, and the inference is almost irresistible. It is also the same inference people make about each other: a person who speaks well is assumed to know what they are talking about, and the assumption is right often enough to be useful and wrong often enough to be dangerous. What is new about machine fluency is not the inference but the volume of occasions on which it is made.",
            "The interesting question is what kind of evidence fluency actually is. Human fluency is produced by a system that models both the language and something about the world, and the two are entangled, so a human's fluency is weak evidence of the second because it is strong evidence of the first. A machine's fluency is produced by a system that models the language, and the question of whether it models anything else is precisely what is under investigation. Fluency is therefore not evidence about understanding at all. It is the thing to be explained.",
            "The practical consequence is that the tests we use for each other transfer badly. Asking a system a question and evaluating the answer by its plausibility is a test designed for a respondent whose fluency and knowledge are correlated. Applied to a respondent where they may not be, the test measures the fluency very precisely and the knowledge not at all. This is not a flaw in the test's design so much as a mismatch between the test's assumption and the object being tested.",
            "There is a diagnostic consequence that is easy to apply and rarely is. A system that understands something is constrained by it: it will refuse some requests, mark some questions as ill-posed, and produce different wording for the same fact depending on the purpose. A system that models only language has no reason to do any of these, because nothing in fluency requires a refusal. The absences are therefore more informative than the performances, which is an awkward conclusion for an evaluation culture built on demonstrations of capability rather than on tests of its limits.",
            "What would count as better evidence is unglamorous: consistency across restatements, behaviour under conditions where fluency is unhelpful, and a willingness to be wrong in a way that is stable. None of these can be established from a single impressive answer, and all of them require more effort than a conversation. The temptation to evaluate by conversation is not a failure of rigour. It is a consequence of using a familiar instrument on an unfamiliar object, which is a mistake that has a long history and usually ends with the instrument being blamed."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that",
                "options": [
                    "machines cannot understand language.",
                    "fluency is the phenomenon to be explained rather than evidence of understanding, so tests designed for humans transfer poorly.",
                    "human fluency is reliable evidence of knowledge.",
                    "conversation is a poor way to evaluate anything."
                ],
                "answer": 1,
                "why": "The second and third paragraphs state this. The passage carefully says whether a machine models anything beyond language 'is precisely what is under investigation', so it does not settle the question in option 1."
            },
            {
                "type": "inference",
                "q": "Human fluency is only weak evidence of knowledge because",
                "options": [
                    "people exaggerate.",
                    "the language model and the world model in a person are entangled, so fluency mostly reflects the first.",
                    "people are often wrong.",
                    "fluency varies between people."
                ],
                "answer": 1,
                "why": "The passage says a human's fluency 'is weak evidence of the second because it is strong evidence of the first' — the entanglement is what limits the inference."
            },
            {
                "type": "inference",
                "q": "Evaluating an answer by its plausibility 'measures the fluency very precisely and the knowledge not at all' because",
                "options": [
                    "plausibility is subjective.",
                    "the test assumes a correlation between fluency and knowledge that is exactly what is in question for a machine.",
                    "questions are usually ambiguous.",
                    "knowledge cannot be measured."
                ],
                "answer": 1,
                "why": "The passage describes this as 'a mismatch between the test's assumption and the object being tested'. The assumption is the correlation."
            },
            {
                "type": "application",
                "q": "A reviewer is impressed by a system's confident explanation of a technical topic. Following the passage, the most informative next step is",
                "options": [
                    "ask more questions on the same topic.",
                    "ask the system to restate the explanation differently and check for consistency, and probe a case where fluent phrasing is unhelpful.",
                    "accept the explanation, since it is coherent.",
                    "reject it, since machines cannot understand."
                ],
                "answer": 1,
                "why": "These are the passage's own criteria: consistency across restatements and behaviour where fluency is unhelpful. Option 1 repeats the same test that already succeeded."
            },
            {
                "type": "tone",
                "q": "The final sentence's remark about the instrument being blamed is",
                "options": [
                    "a defence of conversation as a method.",
                    "a wry historical observation about how mismatched instruments absorb criticism.",
                    "an attack on evaluators.",
                    "a prediction about language models."
                ],
                "answer": 1,
                "why": "The sentence explains the temptation as 'using a familiar instrument on an unfamiliar object' and notes that history 'usually ends with the instrument being blamed' — an observation about a recurring pattern, not a defence or attack."
            }
        ]
    },
    {
        "id": "rc51",
        "topic": "Water and law",
        "title": "The river that is a person",
        "passage": [
            "Several jurisdictions have granted legal personality to rivers, and the innovation is often reported as a spiritual or cultural recognition. It is that, and it is also a procedural device with a specific function: it gives the river standing, which means that somebody can bring a case on its behalf without having to show that they themselves were harmed. The problem it solves is a real one, because the parties most affected by a river's degradation are frequently diffuse, unborn or in no position to sue.",
            "The device has an ambiguity that its statutes rarely resolve, which is who speaks for the river. A guardian is appointed, but a guardian's view of the river's interests is a judgment, and judgments differ. Is a river harmed by a dam that alters its flow but prevents flooding downstream? The answer depends on whether the river's interest is conceived as its ecological integrity, its historical course, or its service to the people living beside it. Legal personality does not answer that question. It creates a party who must answer it, which is progress and is not the same as a solution.",
            "There is a further difficulty that lawyers notice and ecologists do not, which is that rights are held against someone. A river with standing can sue a polluter, and the remedy is a court order that the polluter must obey. But the largest threats to a river are frequently not acts by a single defendant. They are the accumulated effect of thousands of small withdrawals, each lawful, none of them a wrong that a court can identify. A right is an instrument for addressing a defendant, and the absence of a defendant is not a gap that a right can fill.",
            "What the innovation has actually achieved, in the places where it has been tried, is a change in the burden of proof and the venue. A decision about a river must now be argued in a forum where the river's interest is represented, which means the developer must produce a case rather than merely hold a permit. That is a genuine improvement in the quality of decisions and it is a narrower achievement than the language of rights suggests. The river has not been given a voice. It has been given a lawyer, which is a different and more limited thing."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that legal personality for rivers",
                "options": [
                    "is a spiritual recognition with no legal effect.",
                    "is a procedural device that improves the quality of decisions without resolving whose conception of the river's interest prevails.",
                    "solves the problem of diffuse harms.",
                    "should be abandoned."
                ],
                "answer": 1,
                "why": "The first paragraph names the procedural function and the second says it does not answer the question of the river's interest but creates a party who must. The passage calls it 'a genuine improvement', ruling out options 1 and 4."
            },
            {
                "type": "inference",
                "q": "The ambiguity about who speaks for the river matters because",
                "options": [
                    "guardians may be unqualified.",
                    "the guardian's judgment about the river's interest determines what counts as harm, and reasonable conceptions conflict.",
                    "statutes are badly drafted.",
                    "rivers cannot be represented."
                ],
                "answer": 1,
                "why": "The dam example shows three defensible conceptions of the interest producing different answers. The problem is substantive, not a drafting defect."
            },
            {
                "type": "inference",
                "q": "The difficulty lawyers notice and ecologists do not is that",
                "options": [
                    "rivers are difficult to monitor.",
                    "a right requires a defendant, and the largest harms are accumulated lawful withdrawals with no identifiable defendant.",
                    "courts are slow.",
                    "polluters are hard to find."
                ],
                "answer": 1,
                "why": "The third paragraph states exactly this: 'A right is an instrument for addressing a defendant, and the absence of a defendant is not a gap that a right can fill.'"
            },
            {
                "type": "application",
                "q": "A river is granted personality; a proposed dam would alter its flow but reduce flooding. What does the passage predict?",
                "options": [
                    "The dam will be automatically prohibited.",
                    "The decision will turn on which conception of the river's interest the guardian advances, and that is a judgment rather than a legal deduction.",
                    "The case will be dismissed for lack of standing.",
                    "The river's interests will be balanced arithmetically."
                ],
                "answer": 1,
                "why": "This is the passage's own example, used to show that personality creates a party who must answer the question rather than answering it."
            },
            {
                "type": "tone",
                "q": "The closing sentence — 'a lawyer, which is a different and more limited thing' — is",
                "options": [
                    "contemptuous of lawyers.",
                    "a deflationary but not dismissive assessment, separating what was achieved from what was claimed.",
                    "enthusiastic.",
                    "uncertain about the law."
                ],
                "answer": 1,
                "why": "The sentence reduces a large claim to a smaller achievement while the paragraph has already called that achievement 'genuine'. It is precise, not contemptuous or uncertain."
            }
        ]
    },
    {
        "id": "rc52",
        "topic": "Economic geography",
        "title": "Why cities keep winning",
        "passage": [
            "The persistence of large cities is a puzzle for anyone who expects economic activity to spread. Communications technology was supposed to make location irrelevant, and it has not: the most connected places are also the most concentrated. The explanation usually offered is that cities facilitate the exchange of tacit knowledge, which is the knowledge that cannot be written down and must be acquired by being near someone. This is plausible and it is difficult to test, which has not prevented it from becoming the standard account.",
            "There is a second explanation that requires less of an unobservable. Cities are where a large number of employers are within a short distance of each other, and that density gives a worker an option the same worker does not have in a small town: to change employer without changing home, school or commute. The value of that option is real and it is measurable. It shows up in the wage premium that workers accept for being in a thick labour market, and in the reluctance of two-career households to leave one.",
            "This account has an uncomfortable implication for policy that wants to spread activity. A firm that relocates to a smaller place does not bring the option with it, because the option depends on the presence of alternatives. A subsidy that attracts one large employer to a town therefore creates a place with a dependent workforce, which is the opposite of what the thick market provides, and the workers know it. It is not irrational for a worker to decline a move to a place with one employer, even at a higher nominal wage.",
            "There is a supply-side reason the concentration is self-reinforcing, and it is one that the labour-market account makes easy to see. A worker who has invested in a career, a house and a set of local relationships faces a cost of moving that rises with every year spent, so the thick market attracts people at the stage of life when they can still move and keeps them afterwards. The city therefore accumulates precisely the workers whose skills are hardest to relocate, which raises the value of the option to the next employer and attracts more employers. Small places lose the workers first and the employers afterwards, and the order matters, because it means the employers are responding to a change that has already happened.",
            "The usual response is that a cluster of firms rather than a single firm is what is needed, and this is correct as far as it goes, which is not very far, because a cluster cannot be summoned. What can be done is to improve the option in places that already have several employers, and to be honest that a place with none will struggle to offer it. That is a less ambitious policy than the language of levelling up suggests, and it has the merit of describing a mechanism that can be observed rather than one that has to be assumed."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that cities persist because",
                "options": [
                    "tacit knowledge can only be exchanged in person.",
                    "thick labour markets give workers the option of changing employer without moving, which a single employer cannot provide.",
                    "communications technology has failed.",
                    "workers prefer urban amenities."
                ],
                "answer": 1,
                "why": "The second paragraph offers this as an explanation requiring 'less of an unobservable' than the tacit-knowledge account. The passage presents tacit knowledge as plausible but hard to test, not as the answer."
            },
            {
                "type": "inference",
                "q": "The author calls the tacit-knowledge explanation 'plausible and difficult to test' in order to",
                "options": [
                    "reject it outright.",
                    "establish that the labour-market explanation has an advantage in being observable.",
                    "prove that knowledge cannot be studied.",
                    "praise the standard account."
                ],
                "answer": 1,
                "why": "The following sentence says the alternative 'requires less of an unobservable'. The comparison is about testability, not about truth."
            },
            {
                "type": "inference",
                "q": "A subsidy attracting one large employer to a town creates a 'dependent workforce' because",
                "options": [
                    "wages are low.",
                    "the option to change employer without moving requires alternatives, and a single employer supplies none.",
                    "workers lack skills.",
                    "the firm will leave."
                ],
                "answer": 1,
                "why": "The paragraph says the firm 'does not bring the option with it, because the option depends on the presence of alternatives'. Dependency is the loss of that outside option."
            },
            {
                "type": "application",
                "q": "A region has three mid-sized employers and wants to grow. Following the passage, the most defensible policy is to",
                "options": [
                    "subsidise one large employer to move in.",
                    "support the existing several employers, since the option they jointly create is what makes the place attractive.",
                    "build transport links to the nearest city.",
                    "advertise the region's amenities."
                ],
                "answer": 1,
                "why": "The passage recommends 'improve the option in places that already have several employers'. Option 1 is the single-employer approach it criticises as creating dependency."
            },
            {
                "type": "tone",
                "q": "'Correct as far as it goes, which is not very far' conveys",
                "options": [
                    "agreement.",
                    "a limited concession: the cluster answer is true but does not supply an actionable policy.",
                    "hostility.",
                    "confusion."
                ],
                "answer": 1,
                "why": "The passage grants the claim and then notes 'a cluster cannot be summoned'. The clause measures the distance between a true description and a usable instruction."
            }
        ]
    },
    {
        "id": "rc53",
        "topic": "Ethics of research",
        "title": "The control group's debt",
        "passage": [
            "A trial that establishes a treatment works has usually done so by giving some participants a placebo. Those participants accepted a burden for a benefit that will accrue mostly to others, and the ethical framework that permits this rests on consent and on the trial's scientific value. Both conditions are genuine. Neither is a payment, and the question of what participants are owed after a trial ends is one that the framework does not really address.",
            "The case that the question is live comes from trials of treatments for conditions with no other option. A participant who received a placebo in such a trial may have lost months, and the trial's success means that a treatment now exists which they might benefit from and might not be able to afford. The ordinary response is that this is a matter for health systems rather than for researchers, which is true and functions as a way of allocating the obligation to nobody in particular. A duty that belongs to an institution with no budget for it is a duty that will not be discharged.",
            "The proposals that have been made are modest and they fall into two kinds. The first is a commitment at the point of consent: participants are told what will be available to them afterwards, and the commitment is part of what they agree to. This is honest and it depends on the sponsor's willingness to make a promise it may not be able to keep, since the sponsor does not control a public health system. The second is a fund, contributed to by sponsors, that pays for post-trial access for participants who cannot otherwise obtain the treatment. This is more reliable and it has the merit of pricing the obligation rather than merely acknowledging it.",
            "Neither proposal answers the deeper question, which is whether the participants in a trial are owed something by virtue of having borne a risk for a collective benefit, or only by virtue of having been promised something. The first is a claim about fairness that would apply even to a trial with no promises in it. The second is a claim about contracts and is much easier to administer. The choice between them is not technical, and the fact that it is usually made by default rather than by argument is the most interesting thing about it."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that",
                "options": [
                    "placebo-controlled trials are unethical.",
                    "the existing ethical framework does not address what participants are owed afterwards, and the choice between a fairness and a contract basis is usually made by default.",
                    "participants should be paid.",
                    "sponsors should fund public health systems."
                ],
                "answer": 1,
                "why": "The first paragraph names the gap and the last names the unresolved choice. The passage says consent and scientific value are 'genuine', so it does not condemn the trials."
            },
            {
                "type": "inference",
                "q": "'A duty that belongs to an institution with no budget for it' will not be discharged because",
                "options": [
                    "institutions are indifferent.",
                    "allocating an obligation to a body that has no resources for it removes it from anyone who could act.",
                    "researchers refuse to pay.",
                    "the law forbids it."
                ],
                "answer": 1,
                "why": "The passage describes this as 'a way of allocating the obligation to nobody in particular'. The problem is the allocation, not the institution's attitude."
            },
            {
                "type": "inference",
                "q": "A sponsor-funded post-trial access fund has 'the merit of pricing the obligation' because",
                "options": [
                    "it is cheaper than promises.",
                    "it converts an acknowledgement into a quantified commitment with money attached.",
                    "it avoids consent.",
                    "it transfers the duty to governments."
                ],
                "answer": 1,
                "why": "The contrast is with a promise that may not be kept, and with a duty that has no budget. Pricing means attaching resources, which the passage treats as the difference between acknowledgement and discharge."
            },
            {
                "type": "application",
                "q": "A trial succeeds and its sponsor promises participants 'access where possible'. Applying the passage, the weakness is that",
                "options": [
                    "the promise is too generous.",
                    "the obligation depends on the sponsor's ability and on a health system it does not control, so it may become an acknowledgement without resources.",
                    "participants did not consent.",
                    "the trial should not have used a placebo."
                ],
                "answer": 1,
                "why": "This is the passage's criticism of consent-stage commitments: honest, but dependent on a promise the sponsor may not be able to keep."
            },
            {
                "type": "tone",
                "q": "The final sentence's interest is in",
                "options": [
                    "the legal technicalities.",
                    "how a substantive ethical choice gets made without being argued.",
                    "the cost of trials.",
                    "the conduct of sponsors."
                ],
                "answer": 1,
                "why": "The sentence says the choice is 'usually made by default rather than by argument' and calls that the most interesting thing — an observation about how decisions get made, not about law or cost."
            }
        ]
    },
    {
        "id": "rc54",
        "topic": "Media and memory",
        "title": "The archive that forgets",
        "passage": [
            "The internet was expected to be an archive, and in one respect it is: the volume of material preserved is unprecedented. In another it is the opposite of an archive, because an archive is a place where material is kept in a fixed form and the web is a place where material is continuously revised in place. A page that has been edited has no record of its earlier state unless someone chose to make one, and the someone is usually an organisation with an interest in the record.",
            "The consequences are subtle. A newspaper that corrects an article silently has produced a better article and a worse record; the correction is invisible to anyone who read the earlier version, and the earlier version is gone. A government that updates a guidance page has improved the guidance and destroyed the evidence of what it said when a decision was taken. Neither is misconduct. Both produce a historical record that is systematically biased towards the most recent account of what happened, which is also the account least likely to be critical of the people who wrote it.",
            "The remedies are partial. Web archives take snapshots, and their coverage is uneven and their capture rate is a matter of luck and of what was linked at the time. Legal deposit schemes have been extended to digital material in some countries, and they face a difficulty that print did not: a copy of a page is expensive to keep at scale and impossible to verify against an original that no longer exists in one place. The archive of the web is therefore a set of overlapping partial copies, which is more than nothing and less than a record.",
            "There is a related asymmetry that compounds the first and is often overlooked. Revision in place is cheap and preservation is expensive, so the material most likely to have been preserved is the material that somebody found worth the cost of copying. That selection is not random: it favours the prominent, the cited, the legally required and the scandalous, and it neglects the ordinary page that nobody thought to save. Printed ephemera had the same problem, and libraries solved part of it by depositing everything, which is a strategy that scales badly when everything is a different size each day.",
            "What this changes is the kind of question a historian can ask. For print, the question was what was published and when. For the web, the question is what a page said at a moment, and the answer depends on whether anyone was watching at that moment. This shifts the study of the recent past towards institutions that kept records of their own and away from the public record, which is a quiet redistributive effect with consequences that nobody chose. The archive has not disappeared. It has been privatised by accident."
        ],
        "questions": [
            {
                "type": "main-idea",
                "q": "The passage's central argument is that",
                "options": [
                    "the internet preserves too little material.",
                    "continuous in-place revision makes the web a poor archive, biasing the record towards the most recent account and shifting historical study towards institutions that kept their own copies.",
                    "newspapers should not correct errors.",
                    "web archives are useless."
                ],
                "answer": 1,
                "why": "The second and fourth paragraphs carry this. The passage says the volume preserved is 'unprecedented' (contradicting option 1), calls corrections a 'better article' (contradicting option 3), and calls web archives 'more than nothing'."
            },
            {
                "type": "inference",
                "q": "A silent correction produces 'a better article and a worse record' because",
                "options": [
                    "the correction may be wrong.",
                    "the current text improves while the evidence of what was previously published is lost.",
                    "readers prefer the original.",
                    "editors are careless."
                ],
                "answer": 1,
                "why": "The passage states the two effects directly and adds that the earlier version is gone. The point is the trade between present accuracy and historical evidence."
            },
            {
                "type": "inference",
                "q": "The record is 'biased towards the account least likely to be critical of the people who wrote it' because",
                "options": [
                    "writers are self-serving.",
                    "the most recent version, which is what survives, is the one its authors had reason to prefer.",
                    "critics do not use the internet.",
                    "archives are selective."
                ],
                "answer": 1,
                "why": "The mechanism follows from revision in place: whoever last edited controls what remains, so the surviving text reflects their interest."
            },
            {
                "type": "application",
                "q": "A ministry revises its pandemic guidance weekly, replacing the old text each time. Following the passage, the consequence for a later inquiry is",
                "options": [
                    "the inquiry will have better guidance to read.",
                    "the inquiry cannot establish what the guidance said when a decision was taken, unless a copy was kept elsewhere.",
                    "the inquiry can rely on the ministry's current page.",
                    "no consequence, since the changes are improvements."
                ],
                "answer": 1,
                "why": "The passage's own example is a government updating a guidance page and destroying the evidence of what it said when a decision was taken."
            },
            {
                "type": "tone",
                "q": "The phrase 'privatised by accident' conveys",
                "options": [
                    "support for private archives.",
                    "an unplanned transfer of the public record into the hands of whoever chose to keep copies.",
                    "criticism of technology companies.",
                    "a legal argument."
                ],
                "answer": 1,
                "why": "The phrase describes an outcome nobody chose, in which record-keeping becomes a private function because public copying is incomplete. There is no advocacy for privatisation and companies are not named."
            }
        ]
    }
]
