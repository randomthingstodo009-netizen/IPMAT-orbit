# -*- coding: utf-8 -*-
"""Paragraph-jumble authoring record, sets 1-5.

Each entry gives the four sentences in their CORRECT order, plus a scramble
permutation p.  The displayed item shows sentences numbered 1-4 in the order

    correct[p[0]], correct[p[1]], correct[p[2]], correct[p[3]]

so displayed sentence i (1-based) is correct[p[i-1]].  The key is the list of
displayed numbers read in correct order:

    key = ''.join(str(p.index(c) + 1) for c in range(4))

Computing the key from the permutation rather than typing it by hand removes
the one error that is easy to make and fatal to spot later.

Calibration is IPMAT Indore 2026 Q86-Q90 (see tools/parajumbles/README.md):
four sentences, typed four-digit answer, no options on screen, and the order
fixed by connectives, pronoun reference and a mandatory pair rather than by
topic.  Difficulty is carried by the pair, not by the vocabulary.
"""

SETS = {}

SETS[1] = dict(
    title="Science and evidence",
    subtitle="Replication, peer review, and what a measurement can carry",
    items=[
        dict(
            correct=[
                "A finding that depends on a dozen small decisions — which cells to exclude, "
                "which outcome to report first — will not travel, because the next laboratory "
                "makes a different dozen.",
                "When a result is replicated, then, what has been shown is that two laboratories "
                "making their own unreported choices arrived at the same place.",
                "That is a stronger claim than it sounds, and a weaker one than it is usually "
                "taken to be.",
                "The replication failure, on this account, is not an accusation of fraud; it is a "
                "measurement of how much of the published record rests on decisions nobody reported.",
            ],
            p=[2, 0, 3, 1],
            why="'Then' in sentence 2 follows from the claim about travel; 'That' in 3 refers to "
                "what 2 has just shown; 'on this account' closes the paragraph by drawing the "
                "consequence. Beginning at 3 leaves 'That' with nothing behind it.",
        ),
        dict(
            correct=[
                "Peer review is often defended as a filter, but it is better understood as a "
                "negotiation.",
                "This is a real function, and it is not the one the word 'filter' describes.",
                "The reviewer who asks for a further experiment is not testing a claim; they are "
                "asking what the authors are willing to spend to keep it.",
                "What survives is therefore not the most defensible claim but the one whose "
                "authors had the resources and the patience to satisfy three anonymous readers.",
            ],
            p=[3, 0, 1, 2],
            why="Sentence 1 sets up the contrast between 'filter' and 'negotiation'; 2 concedes "
                "that the negotiation is a real function while denying it is filtering; 3 supplies "
                "the mechanism; 'therefore' in 4 draws the conclusion. The word 'filter' in 2 has "
                "to have been used already.",
        ),
        dict(
            correct=[
                "The file-drawer problem is usually described as a publishing bias, which makes it "
                "sound like a matter of editorial taste.",
                "It is better described as an arithmetic one: the reported effects are drawn from "
                "a distribution whose unpublished half is systematically smaller.",
                "A laboratory that runs ten studies and reports the one that worked has not lied "
                "about any of them.",
                "What it has done is change the population from which the published estimate is "
                "drawn.",
            ],
            p=[1, 3, 0, 2],
            why="'It is better described' must follow the description it corrects. Sentence 3 "
                "answers the implied charge of dishonesty, and 'What it has done' in 4 refers to "
                "that laboratory. Putting 4 before 3 leaves 'it' with no owner.",
        ),
        dict(
            correct=[
                "A pre-registered study fixes its outcomes before the data arrive, and the fixing "
                "is the whole of its value.",
                "The point is not that the plan will be followed; it is that any departure from it "
                "becomes a visible event rather than an unreported one.",
                "Registration therefore does not prevent a researcher from choosing a flattering "
                "analysis.",
                "It makes that choice cost something, which is the most that any procedure can do.",
            ],
            p=[2, 1, 3, 0],
            why="Sentence 1 must precede 'The point' and 'any departure from it'. The 'therefore' "
                "in 3 needs the visibility mechanism of 2, and 'It makes that choice cost "
                "something' picks up 'choosing a flattering analysis' directly.",
        ),
        dict(
            correct=[
                "A significance threshold is a convention, and its arbitrariness is not a scandal "
                "so much as a warning.",
                "What it warns about is the difference between asking whether an effect could "
                "plausibly be zero and asking whether it is large enough to matter.",
                "The first question has a yes-or-no answer that a formula supplies; the second has "
                "an answer that depends on a judgement nobody has written down.",
                "Journals that publish the first and call it the second have not made an error of "
                "arithmetic.",
            ],
            p=[1, 3, 2, 0],
            why="'What it warns about' must follow the warning. 'The first question ... the second' "
                "in 3 requires the two questions to have been named in 2, and 4 closes by naming "
                "the substitution those two labels make possible.",
        ),
        dict(
            correct=[
                "A model calibrated on a historical record will reproduce that record, and "
                "reproducing it is not evidence about anything else.",
                "The performance on the calibrated quantity is uninformative for a reason that is "
                "easy to state and easy to forget: the data that would test the model were used to "
                "build it.",
                "What remains testable is the structure — whether the mechanism the model assumes "
                "is the one doing the work.",
                "That question cannot be answered by a better fit, only by an experiment or an "
                "anomaly the structure did not anticipate.",
            ],
            p=[3, 0, 2, 1],
            why="Sentence 1 is the general claim the paragraph then explains; 2 gives the reason. "
                "'What remains testable' in 3 depends on the earlier statement that the calibrated "
                "quantity is not testable, and 'That question' in 4 points back to structure.",
        ),
        dict(
            correct=[
                "Scientific consensus is often described as agreement, which makes dissent look "
                "like a challenge to it.",
                "It is better described as a division of labour: most of the community accepts most "
                "of a framework most of the time, and the work is done inside it.",
                "Disagreement at the edges is therefore normal and is, in a real sense, the "
                "framework functioning.",
                "The dissent that threatens a consensus is not the dissent at the edges but the "
                "kind that withdraws from the division of labour altogether.",
            ],
            p=[0, 1, 3, 2],
            why="'It is better described' needs the description it replaces. 'Therefore' in 3 "
                "follows from the division of labour in 2, and 4 contrasts two kinds of dissent "
                "using the 'edges' / 'altogether' distinction 3 has just introduced.",
        ),
        dict(
            correct=[
                "An anomaly is not a fact that contradicts a theory; it is a fact that a community "
                "has decided is worth explaining.",
                "That decision is social, and it depends on how much else the theory is doing and "
                "how many people would be inconvenienced by abandoning it.",
                "The same observation can therefore sit unnoticed for decades and then become "
                "decisive within a year.",
                "What changed in that year was not the observation, which had been in print since "
                "the original report and had been read, by everyone who needed to read it, as a "
                "detail.",
            ],
            p=[1, 0, 3, 2],
            why="'That decision' in 2 must follow the decision named in 1. The 'therefore' in 3 "
                "rests on the social account of 2, and 4 corrects the natural reading of 'become "
                "decisive' before it can harden.",
        ),
        dict(
            correct=[
                "A citation is usually read as evidence that the cited work is correct, and it is "
                "more often evidence that the citing author needed a warrant for a sentence.",
                "The two are different, and the difference compounds: a paper cited for a claim it "
                "did not make will be read by the next author only as a citation.",
                "Over enough rounds, and with enough authors who have no reason to go back to the "
                "original, the citation becomes the claim.",
                "This is why retractions are so disruptive out of proportion to the error they "
                "correct.",
            ],
            p=[3, 1, 0, 2],
            why="'The two are different' requires the two readings to have been stated. Sentence 3 "
                "compresses the compounding that 2 described, and 'This is why' in 4 refers to that "
                "compression rather than to any single bad citation.",
        ),
        dict(
            correct=[
                "Measuring a social quantity requires a decision about what the quantity is, and "
                "that decision is not in the data.",
                "An unemployment rate, for example, must first decide who is looking for work, and "
                "different decisions give different rates from the same survey.",
                "The number that reaches a headline is therefore the end of a chain of judgement "
                "rather than the beginning of one.",
                "Reporting it without the chain is not a simplification of the finding; it is a "
                "different finding.",
            ],
            p=[0, 2, 1, 3],
            why="'An unemployment rate, for example' needs the general claim of 1 to exemplify. "
                "'Therefore' in 3 follows the example, and 'without the chain' in 4 points back to "
                "the chain named in 3.",
        ),
    ],
)

SETS[2] = dict(
    title="Economics and incentives",
    subtitle="Measures, prices, and the contracts that set the terms",
    items=[
        dict(
            correct=[
                "When a measure becomes a target, it stops measuring what it was chosen to measure.",
                "The reason is not that people are dishonest but that a measure is always cheaper "
                "to move than the thing it stands for.",
                "A hospital judged on waiting times can reduce them by discharging patients "
                "earlier, and the discharge is a real change in the number and not a real change "
                "in care.",
                "The measure has therefore done its job and destroyed its usefulness in the same "
                "act.",
            ],
            p=[2, 0, 3, 1],
            why="'The reason' must follow the claim it explains. The hospital is an illustration of "
                "the cheapness claim, and 'therefore' in 4 closes on the tension between doing a "
                "job and losing the use of it.",
        ),
        dict(
            correct=[
                "A subsidy is defended as a correction to a market that has priced something "
                "wrongly.",
                "That defence requires the correcting authority to know the right price, which is "
                "the same knowledge the market was said to lack.",
                "The subsidy is therefore justified by a claim about information that the authority "
                "cannot make good.",
                "This does not make subsidies wrong; it makes the argument for them weaker than the "
                "confidence with which it is usually advanced.",
            ],
            p=[3, 1, 2, 0],
            why="'That defence' in 2 requires the defence to have been named. 'Therefore' in 3 "
                "draws the information conclusion, and 4 concedes the practice while withdrawing "
                "the confidence, which only works as the final move.",
        ),
        dict(
            correct=[
                "A platform is not a market with a fee; it is a market that the platform can "
                "redesign.",
                "The redesign is invisible to the participants, who experience it as a change in "
                "what their customers happen to want.",
                "This is why the harms that platforms produce are so hard to attribute: each is a "
                "consequence of a parameter nobody can see.",
                "Regulating them as though they were shops therefore misses the thing that "
                "distinguishes them.",
            ],
            p=[2, 3, 1, 0],
            why="'The redesign' in 2 needs the redesign named in 1. 'This is why' in 3 refers to the "
                "invisibility of 2, and 'therefore' in 4 depends on the attribution problem stated "
                "in 3.",
        ),
        dict(
            correct=[
                "Insurance markets fail in a particular way: the people who most need cover are the "
                "ones most willing to pay for it.",
                "A premium set at the average cost therefore attracts the costly and repels the "
                "cheap, and the average rises.",
                "The spiral that follows is not a failure of competition; it is competition working "
                "on a population that the price has itself selected.",
                "Mandates and risk pools are attempts to break the spiral by removing the choice "
                "that drives it.",
            ],
            p=[1, 2, 3, 0],
            why="'Therefore' in 2 follows from the sorting described in 1. 'The spiral that follows' "
                "requires the rising average of 2, and 4 responds to the spiral only once 3 has "
                "named it.",
        ),
        dict(
            correct=[
                "A price is information compressed into a number, and the compression is what makes "
                "it useful.",
                "What it cannot carry is the reason for the number, which is why a price movement "
                "reads the same whether it reflects scarcity or a rumour.",
                "Markets are efficient at transmitting the signal and silent about its source.",
                "That silence is a feature in ordinary times and a hazard when the rumour is the "
                "thing that matters.",
            ],
            p=[0, 2, 3, 1],
            why="'That silence' in 4 can only follow a sentence that names silence, which is 3. "
                "Sentence 2's 'What it cannot carry' needs the compression of 1 to have been "
                "stated, so 1 and 2 belong together just before the closing concession.",
        ),
        dict(
            correct=[
                "A pay gap between two people doing the same job is usually read as a fact about "
                "employers, and it is often a fact about who was willing to ask.",
                "An offer made to one candidate and not to another is not a decision about the job; "
                "it is a decision about how much the employer expects to be resisted.",
                "The gap is therefore a record of past negotiation as much as a record of present "
                "prejudice, and the two are nearly impossible to separate after the event.",
                "This is why disclosure of pay bands changes less than its advocates expect: it "
                "publishes the outcome and leaves the asking untouched.",
            ],
            p=[3, 2, 0, 1],
            why="'The constraint is therefore' must follow the illustration of the constraint, not "
                "the definition. Sentence 4 supplies the evidence for the menu claim, so it sits "
                "between the example and the conclusion that names the menu.",
        ),
        dict(
            correct=[
                "A central bank's independence is defended on the ground that monetary policy is "
                "too important to be left to politicians.",
                "The argument is not that bankers are wiser but that the costs of an inflation are "
                "delayed and the benefits of the spending that causes it are immediate.",
                "Independence is therefore a device for making a government bear a cost it would "
                "otherwise discount.",
                "It works only while the arrangement itself is credible, which is a political fact "
                "and not a legal one.",
            ],
            p=[0, 3, 2, 1],
            why="'The argument is not that' repairs the defence, so the defence has to come first. "
                "'Therefore' in 3 draws the discounting conclusion, and 4's concession about "
                "credibility must come last because it withdraws the guarantee 3 just gave.",
        ),
        dict(
            correct=[
                "The case for trade is a case about aggregate gains, and it has never been a case "
                "about who receives them.",
                "This is not a defect in the argument; it is the argument, and the two claims are "
                "routinely confused.",
                "A tariff that protects an industry costs the consumers of that industry's output "
                "more than it pays its workers, but the consumers are diffuse and the workers are "
                "not.",
                "The politics follows the concentration, which is why the aggregate case loses "
                "elections it should win.",
            ],
            p=[2, 1, 3, 0],
            why="'This is not a defect' requires the limitation to have been stated in 1. The "
                "tariff illustrates the diffusion, and 'The politics follows the concentration' "
                "generalises the example rather than the definition.",
        ),
        dict(
            correct=[
                "A public good is defined by two properties that have nothing to do with whether "
                "it is good for the public: it is hard to exclude people from, and one person's "
                "use of it does not diminish what is left for another.",
                "Both properties are technological rather than moral, and both are therefore "
                "things that a change in the technology can take away.",
                "A lighthouse was once the standard example and is now a poor one, since a signal "
                "can be encrypted and a broadcast can be charged for.",
                "The category is therefore a claim about the cost of exclusion at a moment, not a "
                "fact about the thing itself.",
            ],
            p=[3, 0, 1, 2],
            why="'Both properties' in 2 needs the two properties named in 1. The lighthouse revises "
                "the standard example, and 'The category is therefore' closes by generalising the "
                "revision into a claim about time.",
        ),
        dict(
            correct=[
                "A debt is a promise about the future, and its size is meaningless without the "
                "income against which it will be repaid.",
                "This is why a ratio is the only sensible measure and why the ratio's denominator is "
                "where the argument always goes.",
                "Whether growth will arrive is the one thing neither creditor nor debtor knows, and "
                "it is the thing the whole arrangement rests on.",
                "The confidence with which such debts are discussed is therefore borrowed from a "
                "forecast that nobody has made explicit.",
            ],
            p=[2, 3, 0, 1],
            why="'This is why a ratio' in 2 requires the income comparison of 1. 'The confidence ... "
                "is therefore borrowed' needs the unknown growth of 3 to be in place, so 3 precedes "
                "4 and both follow the ratio.",
        ),
    ],
)

SETS[3] = dict(
    title="Language and meaning",
    subtitle="Usage, ambiguity, and what a word carries",
    items=[
        dict(
            correct=[
                "A dictionary records what a word has been used to do, and the record is always "
                "behind the use.",
                "This is not a failure of the editors, who work from evidence and cannot work from "
                "anything else.",
                "It is a consequence of the method: an entry can only be written once a usage has "
                "become common enough to have left a trail.",
                "The lag is therefore structural, and the complaint that dictionaries are behind the "
                "language is a complaint about what a dictionary is.",
            ],
            p=[0, 2, 3, 1],
            why="'This is not a failure of the editors' requires the lag to have been described, "
                "which 1 does. 'It is a consequence of the method' expands the defence, and "
                "'therefore' in 4 closes on the nature of the object.",
        ),
        dict(
            correct=[
                "A translation is judged by fidelity, and fidelity is measured against a decision "
                "about which feature of the original matters.",
                "Two translators can therefore both be faithful and produce incompatible sentences.",
                "The disagreement that follows is not about skill; it is about which loss is "
                "tolerable.",
                "Calling one of them inaccurate settles the argument by assuming the answer to the "
                "question being argued.",
            ],
            p=[0, 2, 1, 3],
            why="'Two translators can therefore' follows from the decision about which feature "
                "matters. 'The disagreement that follows' needs the incompatible sentences of 2, "
                "and 4 answers the move made in 3.",
        ),
        dict(
            correct=[
                "Legal language is often criticised for its length, and the length is usually doing "
                "work.",
                "A clause that lists four cases instead of one exists because a court once found a "
                "fifth.",
                "The redundancy is therefore an accumulated record of failure, and each addition "
                "answers a specific loss.",
                "Simplifying it is possible, and the simplification transfers the risk of that fifth "
                "case to whoever is advised by the simplified text.",
            ],
            p=[2, 3, 1, 0],
            why="'A clause that lists four cases' exemplifies the length-work claim of 1. 'Therefore "
                "an accumulated record' needs the example, and 4's caveat about simplification must "
                "follow the diagnosis it qualifies.",
        ),
        dict(
            correct=[
                "Jargon is condemned as obscurity, and its more common function is precision.",
                "A term of art exists because the ordinary word carries associations that the "
                "specialist cannot afford.",
                "This is why the same document can be clear to a profession and opaque to everyone "
                "else without either group being wrong about it.",
                "The complaint about jargon is usually a complaint about being outside the "
                "profession, which is a real grievance and not a linguistic one.",
            ],
            p=[3, 2, 1, 0],
            why="'A term of art exists' explains the precision claim in 1. 'This is why' in 3 refers "
                "to the unaffordable associations, and 4 renames the complaint once the mechanism "
                "is in place.",
        ),
        dict(
            correct=[
                "A metaphor is not decoration added to an argument; it is a decision about which "
                "features of a case are the ones worth noticing.",
                "Calling a market efficient invites attention to throughput and away from "
                "distribution, and the invitation is not neutral.",
                "The choice of metaphor is therefore an argument in miniature, made before the "
                "reasoning begins.",
                "Arguments that disagree about a metaphor are not really disagreeing about the "
                "evidence.",
            ],
            p=[0, 1, 3, 2],
            why="'Calling a market efficient' instances the decision described in 1, so 1 precedes "
                "it. 'The choice of metaphor is therefore' generalises the example, and 4 draws the "
                "consequence for disagreement last.",
        ),
        dict(
            correct=[
                "A euphemism is usually analysed as a word that hides, and its more interesting use "
                "is a word that permits.",
                "A phrase like 'collateral damage' does not conceal the deaths; it supplies a "
                "category in which the deaths can be reported without requiring a response.",
                "The function is therefore not deception but the management of what an audience is "
                "expected to feel.",
                "This is why euphemisms survive exposure: a reader who knows exactly what the phrase "
                "means can still use it.",
            ],
            p=[1, 0, 2, 3],
            why="'A phrase like collateral damage' illustrates the permitting claim. 'The function "
                "is therefore' names the management of feeling, and 'This is why euphemisms survive "
                "exposure' needs both the function and the denial of deception in place.",
        ),
        dict(
            correct=[
                "Grammatical agreement is a small system that carries a large amount of information "
                "at no cost to the reader.",
                "A verb that matches its subject tells the reader, without a separate word, which "
                "noun is the actor.",
                "When the agreement slips, the reader does not usually notice the error; they notice "
                "that the sentence has become harder to hold.",
                "The cost is therefore paid in comprehension rather than in correctness, which is "
                "why the mistake survives proofreading.",
            ],
            p=[2, 1, 0, 3],
            why="'A verb that matches its subject' instances the information claim of 1. 'When the "
                "agreement slips' needs the system to have been named, and 'The cost is therefore' "
                "converts the difficulty of 3 into a claim about where the cost falls.",
        ),
        dict(
            correct=[
                "A dialect is a language without an army, and the definition is sociological rather "
                "than linguistic.",
                "The features that distinguish one are no more systematic than the features that "
                "distinguish the other, and the boundary is drawn by institutions.",
                "This is why the same speech can be a dialect in one country and a language in the "
                "next.",
                "The distinction is therefore about standing and not about structure, and arguments "
                "that treat it as structural are arguments about standing in disguise.",
            ],
            p=[3, 0, 2, 1],
            why="'The features that distinguish one' needs the dialect-language pair from 1. 'This is "
                "why the same speech' follows the institutional boundary, and 'therefore' in 4 "
                "generalises once the boundary has been located.",
        ),
        dict(
            correct=[
                "The entries in a dictionary are chosen, and the choosing is the part of the work "
                "that is never shown.",
                "A word that appears in no entry has not been judged incorrect; it has been judged "
                "not worth the space.",
                "Absence from the record is therefore not evidence of absence from the language.",
                "The inference from 'not in the dictionary' to 'not a word' is a claim about "
                "editorial judgement that is being presented as a claim about the language.",
            ],
            p=[1, 3, 0, 2],
            why="'A word that appears in no entry' illustrates the invisible choosing of 1. 'Absence "
                "from the record is therefore' follows the space judgement, and 4 names the "
                "inference only after the distinction has been drawn.",
        ),
        dict(
            correct=[
                "Rhetoric is taught as the art of persuasion and practised mostly as the art of "
                "being difficult to answer.",
                "The two are not the same, and the gap between them is where most political speech "
                "does its work.",
                "A claim framed so that any reply concedes something is not a stronger claim; it is "
                "a claim that has moved the argument onto ground it chose.",
                "Judging such speech by whether it persuaded therefore misses the technique "
                "entirely.",
            ],
            p=[2, 0, 1, 3],
            why="'The two are not the same' requires the two arts named in 1. 'A claim framed so "
                "that any reply concedes something' instances the gap, and 'Judging such speech by "
                "whether it persuaded' needs that instance to refer back to.",
        ),
    ],
)

SETS[4] = dict(
    title="Technology and society",
    subtitle="Automation, algorithms, and the price of convenience",
    items=[
        dict(
            correct=[
                "Automation is usually discussed as a question about jobs, and the jobs are the "
                "least interesting part of it.",
                "A task that is automated is decomposed, and the decomposition is a decision about "
                "which parts of the work were ever the work.",
                "This is why the same technology can deskill one occupation and enrich another "
                "without any difference in capability.",
                "The interesting question is therefore what a machine is allowed to decide, not how "
                "many people it replaces.",
            ],
            p=[3, 1, 2, 0],
            why="'A task that is automated is decomposed' elaborates on the claim that jobs are not "
                "the interesting part. 'This is why the same technology' follows the decomposition, "
                "and 'therefore' in 4 restates the opening distinction as a conclusion.",
        ),
        dict(
            correct=[
                "An algorithmic decision is defended on the ground that it is consistent, and "
                "consistency is exactly what it delivers.",
                "A rule applied to everyone in the same way will also apply a historical pattern to "
                "everyone in the same way.",
                "The defence and the objection are therefore the same property, described from two "
                "directions.",
                "This is why audits that look for bias in the model find it, and why removing it "
                "usually removes the consistency that was the point.",
            ],
            p=[2, 0, 3, 1],
            why="'A rule applied to everyone' follows from the consistency claim. 'The defence and "
                "the objection are therefore' needs both to have been stated, and 'This is why "
                "audits' draws the practical consequence last.",
        ),
        dict(
            correct=[
                "Privacy is usually described as a right to keep information secret, and almost "
                "nothing that matters is secret.",
                "What matters is the ability to control the context in which information is "
                "interpreted.",
                "A medical fact shared with a doctor and a medical fact shared with an employer are "
                "the same fact and a different disclosure.",
                "Framing privacy as secrecy therefore makes the ordinary case invisible, because "
                "nothing was secret in it.",
            ],
            p=[0, 3, 2, 1],
            why="'What matters is the ability to control the context' contrastively replaces the "
                "secrecy framing of 1. The medical example instances contextual control, and "
                "'therefore' in 4 closes on the failure of the secrecy frame.",
        ),
        dict(
            correct=[
                "A social platform does not sell attention; it sells the capacity to interrupt.",
                "The distinction matters because interruption can be priced and attention cannot, "
                "and the price shapes what gets built.",
                "This is why the design question is never whether to interrupt but how often, and "
                "the answer is settled by what a user will tolerate before leaving.",
                "The product that results is therefore an equilibrium between revenue and "
                "abandonment, and it is nobody's intention.",
            ],
            p=[3, 1, 0, 2],
            why="'The distinction matters' needs the distinction between attention and interruption "
                "to have been drawn. 'This is why the design question' follows from priceability, "
                "and 'therefore' in 4 generalises into the equilibrium claim.",
        ),
        dict(
            correct=[
                "A search engine answers a question by deciding which question was asked, and that "
                "decision is the product.",
                "Two users typing the same words can therefore receive results that answer different "
                "questions.",
                "The disagreement about what a search engine 'should' return is not a disagreement "
                "about ranking; it is a disagreement about the inferred question.",
                "This is why the arguments are so intractable: neither side can inspect the "
                "inference that the other is making.",
            ],
            p=[1, 2, 0, 3],
            why="'Two users typing the same words can therefore' follows from the decision about "
                "which question was asked. 'The disagreement ... is not a disagreement about "
                "ranking' reframes the debate, and 'This is why the arguments are so intractable' "
                "closes on that reframing.",
        ),
        dict(
            correct=[
                "Encryption is often described as a way of keeping secrets, and its more important "
                "function is making promises possible.",
                "A message that cannot be read in transit is a message that two parties can rely on "
                "without trusting everyone in between.",
                "This is why the same technology that protects a dissident also protects a criminal, "
                "and why the two cannot be separated.",
                "The argument against strong encryption is therefore an argument against a class of "
                "promises, made by people who depend on that class.",
            ],
            p=[1, 3, 2, 0],
            why="'A message that cannot be read in transit' explains the promise claim. 'This is why "
                "the same technology' follows the reliance mechanism, and 'The argument against "
                "strong encryption is therefore' generalises once the dependence is in view.",
        ),
        dict(
            correct=[
                "A recommendation system is usually described as predicting what a person will "
                "want, and it is more accurately described as choosing what a person will be shown.",
                "The distinction matters because a prediction can be wrong and a choice cannot: the "
                "system is not asked whether the missing options were better.",
                "This is why the same user can be well served and badly informed at once, without "
                "either fact showing up in the engagement figures.",
                "Evaluating such a system on what it predicted therefore misses the half of its "
                "behaviour that no prediction covers.",
            ],
            p=[2, 1, 3, 0],
            why="'A page that is edited' illustrates revision in place from 1. 'The consequence is' "
                "follows the interested archivist, and 'Preservation is therefore a private act' "
                "closes by naming the accidental outcome.",
        ),
        dict(
            correct=[
                "A repair manual and a warranty are both written for a machine that is expected to "
                "fail, and only one of them is read by the person who owns it.",
                "The manual assumes a user who can act; the warranty assumes a user who can only "
                "claim, and the two assumptions produce very different documents.",
                "This is why the right to repair is argued about parts rather than about "
                "instructions: a manual is useless without the component it describes.",
                "The paperwork was never the obstacle, which is what the argument keeps discovering.",
            ],
            p=[2, 1, 0, 3],
            why="'The inference is the one we make about each other' expands the inference named in "
                "1. 'Fluency is therefore not evidence' draws the reversal, and 4 explains what "
                "follows for testing once the reversal is accepted.",
        ),
        dict(
            correct=[
                "Infrastructure is invisible while it works, and its invisibility is the reason it "
                "is underfunded.",
                "A bridge that does not fail produces no event, and a budget that prevents an event "
                "produces no evidence that it did anything.",
                "Maintenance is therefore always competing with something that can be photographed.",
                "The failures that follow are attributed to the last administration unlucky enough "
                "to be in office when the arithmetic arrived.",
            ],
            p=[3, 2, 0, 1],
            why="'A bridge that does not fail' illustrates the invisibility claim. 'Maintenance is "
                "therefore always competing' follows the absence of evidence, and 4 describes the "
                "attribution only once the competition has been named.",
        ),
        dict(
            correct=[
                "A standard is a decision that has been frozen, and its authority comes from the "
                "freezing rather than from the decision.",
                "This is why a technically inferior standard can outlive a better one: what is being "
                "protected is the investment everyone has already made.",
                "The cost of change is therefore paid by whoever moves first, and the benefit is "
                "collected by everyone.",
                "Standards improve slowly for the same reason that they work at all.",
            ],
            p=[0, 3, 1, 2],
            why="'This is why a technically inferior standard' requires the freezing claim of 1 to "
                "have been stated. 'The cost of change is therefore' follows from the protected "
                "investment, and 4 compresses the whole paragraph into a paradox that only reads as "
                "one after 3.",
        ),
    ],
)

SETS[5] = dict(
    title="History and institutions",
    subtitle="Archives, constitutions, and how the past is made legible",
    items=[
        dict(
            correct=[
                "An archive is usually imagined as a store of the past, and it is more accurately a "
                "record of what someone thought worth keeping.",
                "The selection is not random: it favours the prominent, the legally required and the "
                "scandalous, and neglects the ordinary page nobody thought to save.",
                "This is why the surviving evidence systematically overstates the importance of "
                "institutions that kept records.",
                "The silence in an archive is therefore data, and reading it as absence is the "
                "commonest error in the discipline.",
            ],
            p=[3, 0, 2, 1],
            why="'The selection is not random' expands the record-of-selection claim. 'This is why "
                "the surviving evidence' follows the favouring of institutions, and 'therefore' in "
                "4 converts the silence into evidence.",
        ),
        dict(
            correct=[
                "A constitution is written to constrain a future that its authors cannot see, and "
                "the constraint is expressed in language they cannot control.",
                "Broad phrases survive because they can be reinterpreted, which is also why they "
                "constrain so little.",
                "The document that lasts is therefore not the precise one but the one elastic enough "
                "to be argued about.",
                "Precision is a virtue in a contract and a liability in a constitution, for the same "
                "reason in both cases: it fixes the meaning at the moment of drafting.",
            ],
            p=[3, 2, 0, 1],
            why="'Broad phrases survive' contrasts with the fixed meaning of precision in 3, so 3 "
                "must come before the broad-phrase claim it opposes. 'The document that lasts is "
                "therefore' closes on elasticity once both terms are in play.",
        ),
        dict(
            correct=[
                "A bureaucracy is criticised for its rules, and the rules exist to make decisions "
                "reviewable.",
                "A decision that follows no rule cannot be appealed, because there is nothing to "
                "appeal against.",
                "The rigidity that frustrates a citizen is therefore the same property that protects "
                "them, and the two cannot be separated by better management.",
                "Reform that removes the rule removes the remedy, which is why administrative "
                "simplification so often ends in discretion.",
            ],
            p=[1, 2, 3, 0],
            why="'A decision that follows no rule' explains the reviewability claim in 1. 'The "
                "rigidity ... is therefore' identifies rigidity with protection, and 4 draws the "
                "reform consequence last.",
        ),
        dict(
            correct=[
                "A monument is usually read as a statement about the past, and it is better read as "
                "a statement about the politics of the moment it was erected.",
                "What a town chooses to commemorate tells you who had the power to choose, and when.",
                "This is why the removal of a statue is experienced as a loss by people who never "
                "much admired its subject.",
                "What is being defended is not the figure but the settlement the figure was placed "
                "to mark.",
            ],
            p=[1, 0, 2, 3],
            why="'What a town chooses to commemorate' expands the politics-of-the-moment claim. 'This "
                "is why the removal of a statue' follows the power to choose, and 4 names what is "
                "actually defended once the loss has been described.",
        ),
        dict(
            correct=[
                "Historical explanation is usually sought in causes, and the causes on offer are "
                "almost always the ones that were visible at the time.",
                "A decision that was argued over leaves a record of the argument, and a decision that "
                "was obvious leaves nothing.",
                "The archive is therefore full of contests and empty of consensus, which makes "
                "history read as a series of disputes.",
                "This is an artefact of what gets written down and not a finding about how the past "
                "was conducted.",
            ],
            p=[0, 3, 1, 2],
            why="'A decision that was argued over' illustrates the visibility point. 'The archive is "
                "therefore full of contests' follows the asymmetry, and 'This is an artefact' "
                "corrects the impression 3 creates.",
        ),
        dict(
            correct=[
                "Colonial records are unusually complete, and their completeness is a feature of the "
                "administration rather than of the territory.",
                "A government that taxes and registers produces documents in proportion to what it "
                "wanted to count.",
                "The historian who works from those records is therefore studying the coloniser's "
                "questions, whatever the subject of the study.",
                "Recovering the colonised requires reading against the grain of a document that was "
                "never designed to record them.",
            ],
            p=[2, 3, 0, 1],
            why="'A government that taxes and registers' explains the completeness claim. 'The "
                "historian who works from those records is therefore' follows from what was counted, "
                "and 4 prescribes the method only after the bias is established.",
        ),
        dict(
            correct=[
                "Reform is usually proposed as a correction to a failure, and the failure has "
                "already selected the reform.",
                "A system that breaks in a visible place is repaired in that place, which leaves the "
                "invisible parts untouched.",
                "This is why reform tends to strengthen the parts of a system that complain loudest, "
                "and to leave the quiet failures in place.",
                "The resulting institution is therefore a record of its past incidents rather than a "
                "design.",
            ],
            p=[1, 0, 3, 2],
            why="'A system that breaks in a visible place' expands the selected-reform claim of 1. "
                "'This is why reform tends to strengthen' follows the visible repair, and "
                "'therefore' in 4 closes on the institution as a record.",
        ),
        dict(
            correct=[
                "Expertise in government is attacked as a form of unaccountable power, and the "
                "attack is usually answered by pointing at the alternatives.",
                "The answer is weak, because the choice is not between experts and the people but "
                "between different distributions of expertise.",
                "A ministry without specialists does not become democratic; it becomes dependent on "
                "whoever happens to brief the minister.",
                "The real question is therefore whose expertise is contestable and by whom, not "
                "whether expertise should exist.",
            ],
            p=[3, 2, 1, 0],
            why="'The answer is weak' requires the answer named in 1. The briefing sentence instances "
                "the dependence claim, and 'The real question is therefore' restates the issue once "
                "the false choice has been dissolved.",
        ),
        dict(
            correct=[
                "A census is a political instrument that produces a fact, and the fact is only as "
                "stable as the categories it uses.",
                "Categories are chosen by someone, and a group that does not appear as a category "
                "does not appear in the count.",
                "The undercount is therefore not an error to be corrected but a consequence of the "
                "questionnaire.",
                "Populations that were counted differently in different decades cannot be compared "
                "across them, which is a limit on the history the numbers can support.",
            ],
            p=[2, 0, 1, 3],
            why="'Categories are chosen by someone' explains why the fact is unstable. 'The undercount "
                "is therefore not an error' follows the missing group, and 4 extends the consequence "
                "to comparison across decades.",
        ),
        dict(
            correct=[
                "Law and custom are usually described as two sources of obligation, and in practice "
                "custom does the work and law ratifies it.",
                "A rule that no one would enforce is not a rule, and a practice that everyone "
                "follows needs no statute.",
                "The written law is therefore a record of custom at a moment, and its authority "
                "depends on the custom continuing.",
                "Where custom changes first, the law appears to lag, and where the law changes first, "
                "the change is often empty.",
            ],
            p=[1, 2, 0, 3],
            why="'A rule that no one would enforce' explains the ratification claim. 'The written law "
                "is therefore a record' draws the conclusion, and 4 tests it in both directions as "
                "the closing move.",
        ),
    ],
)
