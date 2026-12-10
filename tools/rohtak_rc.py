"""Longer, harder reading comprehension for the IPMAT Rohtak mocks.

Why this file exists
--------------------
The Rohtak mocks carried one 468-514 word passage with six questions, which
satisfied every gate the bank owns. It did not satisfy the exam. The published
Rohtak paper's reasonable-looking passage (565 words, seven questions in the
2019 set) asks things our six items never did: a Roman-numeral
"which of these contribute" item, an EXCEPT item whose wrong option is a
plausible misreading, a tone item over a four-way near-synonym field, and a
synonym question anchored to a stated paragraph.

Several items in this file are deliberately harder than the corresponding real
paper item -- Rohtak's is the floor, not the ceiling -- while keeping the
paper's shape: six questions per passage, the same four-option vocabulary, the
Roman-numeral and EXCEPT formats that appear in the real set.

Authoring rules followed here
-----------------------------
* Every key is provable from the passage text alone. No outside knowledge.
* Every distractor is wrong for a nameable reason: too strong, too weak,
  reversed, true-but-not-the-answer, or a real word used with the wrong sense.
* No "all of the above" and no option that restates the question.
* Vocabulary items use a word that actually appears in the passage, and the
  key is the sense the passage gives it.
"""
from __future__ import annotations

# Each entry: (passage, [(topic, prompt, options, answer_index, explanation), ...])
SETS = [
    # ---------------------------------------------------------------- set 1
    (
        "For most of the twentieth century, journalism was funded by an "
        "accident of packaging. A reader bought a newspaper for the news and "
        "received the advertisements without paying for them; an advertiser "
        "bought space beside the news and received the readers without "
        "knowing which of them mattered. Neither party chose the other. The "
        "arrangement worked because the interests of the three parties were "
        "never required to align, only to coexist.\n\n"
        "The internet dissolved the packaging without dissolving the "
        "interests. News can now be separated from advertising, and is: a "
        "reader who wants the news can reach it without passing an "
        "advertisement, and an advertiser who wants an audience can reach it "
        "without paying a newsroom. What was once a bundle is now two "
        "markets with different customers and different notions of value. "
        "The consequence is not that readers stopped valuing news. It is "
        "that they stopped valuing it enough to fund it directly, having "
        "never been asked to before.\n\n"
        "Two familiar responses follow. The first says the reader must be "
        "taught to pay, and points to subscriptions as evidence that the "
        "lesson is being learned. The second says the advertiser must be "
        "made to pay, and points to the platforms as evidence that the money "
        "still exists, merely in the wrong hands. Both responses accept the "
        "premise that a market failure of this kind can be corrected by "
        "moving money from one pocket to another.\n\n"
        "That premise deserves more scepticism than it receives. "
        "Advertising did not merely pay for journalism; it paid for "
        "journalism of a particular shape -- cheap to produce, broad in "
        "appeal, and refreshed often enough to justify daily purchase. A "
        "subscription model funds a different shape: expensive to produce, "
        "narrow in appeal, and valuable precisely because it need not be "
        "refreshed daily. The question is therefore not who should pay but "
        "what the payer will expect to receive, because the payer will "
        "reliably get it.\n\n"
        "This is why the most common defence of public funding misses the "
        "point. It argues that public money protects journalism from "
        "commercial pressure. In practice public money substitutes a "
        "different set of expectations -- of reach, of balance, of "
        "demonstrable utility to a defined public -- and those expectations "
        "shape the product as surely as an advertiser's did. No funding "
        "arrangement is neutral, and the honest argument is between the "
        "shapes they produce, not between funding and independence. Asking "
        "who should pay is therefore the wrong question; asking what the "
        "payer will demand of the work is the one that decides what readers "
        "actually receive.",
        [
            ("Reading Comprehension",
             "The author's central claim is that",
             ["a market failure in journalism can be corrected by moving "
              "funding from advertisers to readers",
              "public funding is necessary to protect journalism from "
              "commercial pressure",
              "the packaging that funded journalism went undetected for "
              "most of the twentieth century",
              "every funding arrangement imposes its own expectations on the "
              "journalism it pays for"],
             3,
             "The final paragraph states it plainly: \"No funding arrangement "
             "is neutral, and the honest argument is between the shapes they "
             "produce, not between funding and independence.\" The first two "
             "options are the positions the passage sets out to reject; the "
             "third is a detail from paragraph one."),

            ("Reading Comprehension",
             "The phrase \"an accident of packaging\" in the first paragraph "
             "refers to",
             ["the fact that newspapers were sold in a form that combined "
              "news and advertising",
              "the mistake by which advertisers came to fund journalism",
              "the coincidence that readers and advertisers wanted the same "
              "thing",
              "the gradual decline of the printed newspaper"],
             0,
             "The paragraph explains the arrangement: \"A reader bought a "
             "newspaper for the news and received the advertisements without "
             "paying for them.\" The bundle is the accident. Option three is "
             "contradicted directly -- the passage says the parties' interests "
             "\"were never required to align.\""),

            ("Reading Comprehension",
             "According to the passage, subscriptions and platform "
             "advertising are alike in that both",
             ["are more reliable sources of revenue than print advertising "
              "was",
              "preserve the shape of journalism that advertising once funded",
              "treat the problem as one of redirecting money",
              "require the reader to be taught to pay directly"],
             2,
             "\"Both responses accept the premise that a market failure of "
             "this kind can be corrected by moving money from one pocket to "
             "another.\" That is the shared assumption. Option two is wrong "
             "because paragraph four says subscriptions fund a different "
             "shape; option four describes only the first response."),

            ("Reading Comprehension",
             "The author's attitude towards the argument that public money "
             "protects journalism from commercial pressure is best described "
             "as",
             ["unconvinced by the argument, though not dismissive of public "
              "funding as such",
              "hostile to the institution of public funding itself",
              "indifferent, since the passage treats funding as incidental",
              "convinced that it is the only remaining solution"],
             0,
             "The author calls it \"the most common defence\" and says it "
             "\"misses the point\", which is a verdict on the argument. But the "
             "passage goes on to describe what public money does -- \"substitutes "
             "a different set of expectations\" -- rather than calling for it to "
             "end, so the author is sceptical without being hostile to public "
             "funding itself."),

            ("Reading Comprehension",
             "As used in paragraph four, which is the best synonym for "
             "'scepticism'?",
             ["doubt", "hostility", "indifference", "confusion"],
             0,
             "Read the sentence the word sits in before choosing. The author "
             "writes that a premise \"deserves more scepticism than it "
             "receives\" and then spends the next two paragraphs arguing that "
             "the premise is wrong, so the whole passage performs the scepticism "
             "it asks for. That fixes the meaning as doubt -- a refusal to "
             "accept a claim on insufficient evidence. Now test the "
             "distractors against that sentence: hostility would require the "
             "author to be against public funding, but the next paragraph "
             "supports funding while rejecting this particular argument for it; "
             "indifference cannot prompt two paragraphs of argument; and "
             "confusion describes a state of mind, not the weighing of "
             "evidence the sentence calls for."),

            ("Reading Comprehension",
             "Which of the following does the passage suggest about the "
             "interests of readers, advertisers and newspapers in the "
             "twentieth century?\n"
             "I. They were reconciled by the medium's physical form.\n"
             "II. They were actively aligned by editors and proprietors.\n"
             "III. They did not need to coincide for the arrangement to "
             "hold.",
             ["I only", "II only", "I and III only", "II and III only"],
             2,
             "The passage says the arrangement \"worked because the interests "
             "of the three parties were never required to align, only to "
             "coexist\" (III), and that the bundle -- the physical form -- is "
             "what joined them (I). Nothing in the passage credits editors or "
             "proprietors with aligning them, so II is unsupported."),
        ],
    ),
    # ---------------------------------------------------------------- set 2
    (
        "Antibiotic resistance is usually described as a tragedy of the "
        "commons, and the description is accurate but incomplete. In a "
        "classical commons, each user takes a little from a shared stock and "
        "bears only a fraction of the cost of depletion, so the stock is "
        "overused. Resistance fits this shape: every prescriber who "
        "overprescribes gains the whole benefit of treating one patient and "
        "contributes one small increment to a global loss of efficacy. The "
        "prescription is correspondingly familiar -- ration, price, or "
        "regulate the access.\n\n"
        "But the analogy omits the feature that makes resistance so hard to "
        "reverse. A depleted fishery recovers when fishing stops. A "
        "resistant bacterium does not become susceptible when the antibiotic "
        "is withdrawn; it becomes, if anything, more competitive against the "
        "susceptible strains it has outgrown. Resistance is not a stock that "
        "refills. It is a stock that, once spent, is spent, and the "
        "organisms holding it are the ones best placed to keep it.\n\n"
        "This changes what the policy should aim at. If resistance were "
        "reversible, the goal would be to reduce consumption until the "
        "commons recovered, and a target expressed as a percentage reduction "
        "in prescriptions would be a reasonable proxy for success. If it is "
        "not reversible, the goal must be to slow the accumulation of "
        "something that will not be given back, and the relevant question "
        "becomes not how much is prescribed in aggregate but where the last "
        "unreserved drug is being spent. A hospital that uses a "
        "last-line antibiotic freely may consume less total antibiotic than "
        "a farming sector that uses a common one heavily, and still do far "
        "more damage.\n\n"
        "None of this makes conservation pointless; it makes conservation "
        "insufficient. Two further measures follow from the irreversibility "
        "premise and are usually treated as afterthoughts. The first is "
        "investment in genuinely new classes, which alone can restore "
        "options that have been exhausted. The second is the separation of "
        "prescribing decisions from the incentives that reward volume, "
        "because a decision-maker who bears none of the long-run cost will "
        "discount it to nothing.\n\n"
        "The uncomfortable conclusion is that a problem framed as a commons "
        "invites a solution framed as restraint, and restraint is the one "
        "intervention that cannot work on a stock that does not refill. "
        "Framing is not decoration; it selects the policy, and a wrong frame "
        "selects a policy that is well executed and still fails. The cost of "
        "the wrong frame is not an argument lost but a decade spent proving, "
        "expensively, that the frame was wrong.",
        [
            ("Reading Comprehension",
             "As used in paragraph two, which is the best antonym for "
             "'susceptible'?",
             ["resistant", "vulnerable", "exposed", "responsive"],
             0,
             "The passage says a resistant bacterium \"does not become "
             "susceptible when the antibiotic is withdrawn\", so susceptible is "
             "the opposite of resistant. The other three are near-synonyms of "
             "susceptible and would not answer an antonym question."),
            ("Reading Comprehension",
             "The difference the author draws between a fishery and a "
             "resistant bacterium is that",
             ["fishing is easier to regulate than prescribing",
              "a fishery is depleted by many users while resistance is "
              "created by few",
              "a fishery can recover if pressure is removed, whereas "
              "resistance persists and spreads",
              "bacterial resistance cannot be measured, while fish stocks can"],
             2,
             "Paragraph two: \"A depleted fishery recovers when fishing stops. "
             "A resistant bacterium does not become susceptible when the "
             "antibiotic is withdrawn.\" The contrast is recoverability, not "
             "the number of users or measurability."),

            ("Reading Comprehension",
             "It follows from the passage that a hospital using a last-line "
             "antibiotic sparingly but heavily out of proportion to its "
             "needs would",
             ["be doing less damage than a farm using a common antibiotic "
              "widely",
              "show a low aggregate consumption figure that would correctly "
              "indicate low harm",
              "be misjudged by a target based on total antibiotic "
              "consumption",
              "be exempt from the conservation measures the author recommends"],
             2,
             "Paragraph three says the relevant question is \"not how much is "
             "prescribed in aggregate but where the last unreserved drug is "
             "being spent,\" and gives this exact comparison: the hospital "
             "\"may consume less total antibiotic ... and still do far more "
             "damage.\" Option one reverses it; option two is the error the "
             "paragraph corrects."),

            ("Reading Comprehension",
             "The author describes the two further measures as \"usually "
             "treated as afterthoughts\" in order to",
             ["concede that they are less important than conservation",
              "signal that their importance has been underestimated",
              "suggest that they are impractical compared with rationing",
              "criticise the researchers who proposed them"],
             1,
             "The phrase sets up the following sentences, which present the "
             "measures as following from the argument rather than being "
             "optional extras. \"None of this makes conservation pointless; it "
             "makes conservation insufficient\" frames exactly that "
             "revaluation. It is not a concession of lesser importance."),

            ("Reading Comprehension",
             "Which of the following is NOT supported by the passage?",
             ["Resistant organisms may outcompete susceptible ones when "
              "antibiotic use falls",
              "Conservation becomes unnecessary once new classes of "
              "antibiotic are available",
              "Prescribers who bear none of the long-run cost will discount "
              "it",
              "Reducing aggregate antibiotic consumption is a poor measure of "
              "progress against resistance"],
             1,
             "The passage says the opposite of option three: \"None of this "
             "makes conservation pointless; it makes conservation "
             "insufficient,\" so conservation is still required even with new "
             "classes. Options one, two and four are each stated directly -- "
             "the proxy criticism in paragraph three, the competitiveness of "
             "resistant strains in paragraph two, and the discounting of "
             "long-run cost in paragraph four."),

            ("Reading Comprehension",
             "The passage's closing sentence suggests that the choice of "
             "framing",
             ["is a matter of presentation that leaves policy unaffected",
              "determines which policy is attempted and so whether it can "
              "succeed",
              "should be left to those who implement the policy",
              "is less important than the resources devoted to a problem"],
             1,
             "\"Framing is not decoration; it selects the policy, and a wrong "
             "frame selects a policy that is well executed and still fails.\" "
             "Option one is the view the sentence explicitly rejects."),
        ],
    ),
    # ---------------------------------------------------------------- set 3
    (
        "Standards are usually imagined as ceilings: a bar the competent "
        "clear and the incompetent fail to reach. In most institutions they "
        "function as floors instead. A regulation that says a building must "
        "be safe does not make builders strive for unusual safety; it makes "
        "them build to the regulation and stop. The standard becomes the "
        "definition of adequate, and adequate is exactly as much as anyone "
        "will supply.\n\n"
        "The mechanism is not laziness. It is that a standard supplies "
        "information the market would otherwise have to generate, and it "
        "supplies it in a form that settles disputes. Before a standard "
        "exists, a buyer who wants better than average must investigate, "
        "compare and take a risk on a seller's claim. After it exists, the "
        "buyer can ask whether the product meets the standard, and the "
        "seller can answer without being believed. Both sides are better "
        "off, and both sides have stopped looking above the line.\n\n"
        "The effect is strongest where the quality being regulated is hard "
        "to observe. Where a defect is visible, a buyer who is offered more "
        "than the standard can see it and will pay for it. Where a defect is "
        "invisible -- structural strength, hygiene, the diligence behind an "
        "audit -- the standard becomes the only thing the buyer can check, "
        "and so it becomes the only thing the seller is asked to deliver. "
        "The standards that matter most are therefore the ones most likely "
        "to become targets rather than floors.\n\n"
        "This is why the reform that suggests itself, tightening the "
        "standard, tends to disappoint. A tighter ceiling raises the floor "
        "and leaves the mechanism untouched: the industry reorganises around "
        "the new number, the competent clear it, and the frontier stops "
        "moving again a little further along. The one intervention that "
        "alters the mechanism is to make the standard a disclosed minimum "
        "rather than a total description, so that meeting it is reported as "
        "a floor that has been cleared and not as a verdict on the product.\n\n"
        "Whether that is possible depends on a fact about the buyer rather "
        "than the regulator. A buyer who is told only that a product meets "
        "the standard has no way to reward more; a buyer who is told the "
        "margin by which it exceeds the standard does. The information "
        "design, not the number, is what decides whether a standard lifts an "
        "industry or flattens it. Every standard sends two instructions at "
        "once, one about the floor and one about the ceiling, and the second "
        "is rarely written down or intended.",
        [
            ("Reading Comprehension",
             "Based on the passage, all of the following are true EXCEPT",
             ["a standard makes it unnecessary for buyers to investigate "
              "sellers individually",
              "tightening a standard leaves the floor-as-target mechanism "
              "unchanged",
              "buyers reward a product that exceeds the standard when they are "
              "told by how much",
              "a tighter standard makes the industry improve beyond the new "
              "number"],
             3,
             "The fourth paragraph says a tighter standard \"raises the floor and "
             "leaves the mechanism untouched\", so the industry reorganises "
             "around the new number rather than improving past it. The other "
             "three restate paragraphs two, four and five."),

            ("Reading Comprehension",
             "The passage's argument depends most heavily on which assumption?",
             ["that buyers cannot easily assess a product's quality without a "
              "standard to compare it against",
              "that regulators are better informed than the industries they "
              "regulate",
              "that visible defects are more damaging than invisible ones",
              "that industries compete mainly on price rather than quality"],
             0,
             "The whole mechanism runs through the buyer's inability to check "
             "quality: the standard settles what the buyer would otherwise have "
             "to investigate. Option two is the opposite of the passage's "
             "position, which locates the problem in the buyer rather than the "
             "regulator."),

            ("Reading Comprehension",
             "Which of the following, if true, would most weaken the author's "
             "argument?",
             ["industries routinely compete above a disclosed minimum when "
              "buyers can see the margin",
              "regulators consult industry bodies before setting a standard",
              "some standards are written in language that buyers find hard to "
              "read",
              "the cost of compliance with a tighter standard is passed on to "
              "buyers"],
             0,
             "The argument says a standard becomes a target because buyers stop "
             "looking above the line. If buyers can see the margin and reward "
             "it, the mechanism fails -- which is precisely the reform the last "
             "paragraph proposes. The other options do not touch that link."),

            ("Reading Comprehension",
             "The word \"frontier\" in the fourth paragraph is used to mean",
             ["the boundary between regulated and unregulated economic activity",
              "the level of quality at which the standard is set",
              "the point at which a product becomes unsafe",
              "the highest quality currently attainable in the industry"],
             3,
             "Locate the word and look at what it is doing. The sentence reads "
             "\"the competent clear it, and the frontier stops moving again a "
             "little further along\", so the frontier is the thing that moves "
             "forward once the current requirement has been met -- the leading "
             "edge of what is actually being achieved. Two features of the "
             "sentence rule out the alternatives. It moves, which a mere "
             "\"level at which the standard is set\" does not do; and the same "
             "sentence treats the floor as a separate thing from it, so the "
             "frontier cannot be the standard itself. That leaves the highest "
             "quality currently attainable. The regulatory and safety readings "
             "would both have to be supported by the paragraph, and neither "
             "word appears in it."),

            ("Reading Comprehension",
             "Which of the following best describes the relationship between "
             "the fourth and fifth paragraphs?",
             ["The fourth proposes a reform; the fifth states its condition",
              "The fourth describes a failure; the fifth describes a different "
              "failure",
              "The fourth restates the opening claim; the fifth corrects it",
              "The fourth rejects tightening; the fifth endorses it"],
             0,
             "Paragraph four proposes making the standard \"a disclosed minimum "
             "rather than a total description\". Paragraph five opens "
             "\"Whether that is possible depends on a fact about the buyer "
             "rather than the regulator\" -- explicitly a condition on the "
             "proposal, not a competing argument."),

            ("Reading Comprehension",
             "The passage suggests that disclosing the margin by which a "
             "product exceeds a standard would",
             ["make standards unnecessary",
              "give buyers a way to pay for quality above the minimum",
              "increase the cost of compliance for most sellers of regulated "
              "products",
              "reduce the number of products that meet the standard"],
             1,
             "Paragraph five: \"A buyer who is told only that a product meets "
             "the standard has no way to reward more; a buyer who is told the "
             "margin by which it exceeds the standard does.\" The mechanism is "
             "reward, not abolition or cost."),
        ],
    ),

    # ---------------------------------------------------------------- set 4
    (
        "Economic forecasts are graded on a curve that the forecasters "
        "set themselves. A projection is rarely judged against what "
        "happened; it is judged against what other forecasters "
        "projected, and a number that matched the consensus is treated "
        "as sound even when the consensus was wrong. This is not "
        "dishonesty. It is the ordinary logic of a profession whose "
        "product cannot be checked until long after the fee has been "
        "paid, and whose members are rewarded for being plausible in "
        "the present rather than accurate in the future. The discipline "
        "this produces is real but narrow. A forecaster who departs "
        "from the crowd and is right is celebrated once and distrusted "
        "thereafter, because no one can tell a lucky contrarian from a "
        "careless one until the next forecast. A forecaster who stays "
        "with the crowd and is wrong is never blamed at all, since "
        "everyone was wrong together. The career incentive is therefore "
        "to be wrong in company, and a profession that optimises for "
        "that incentive will produce consensus errors with impressive "
        "regularity.\n\n"
        "Weather forecasting is the exception that shows what the rule "
        "requires. Its errors are scored within days, against a measurement "
        "nobody chose after the fact, and the scorer is nature rather than a "
        "client. A weather forecaster who follows the consensus and is wrong "
        "is wrong in public by the weekend, so the cushion that protects an "
        "economic forecaster for a year does not exist. The lesson is not that "
        "meteorologists are braver. It is that the length of the feedback loop "
        "decides how much discipline a profession can be expected to show, and "
        "a field that waits two years to learn whether it was right is asking "
        "its members to be disciplined on credit.\n\n"
        "The usual remedy proposed is accountability: "
        "publish the forecasts, score them publicly, and let the record "
        "speak. It is a good remedy, and it does less than its "
        "advocates expect. Scoring makes a forecaster cautious, and "
        "caution has a shape of its own. A forecast wide enough to be "
        "unfalsifiable always scores as accurate, so a published record "
        "pushes the timid towards vagueness rather than towards "
        "accuracy. The remedy that actually changes behaviour is the "
        "one nobody proposes, because it is uncomfortable for the "
        "people who would have to adopt it: reward the forecaster who "
        "was wrong in an interesting way over the one who was vague in "
        "a safe one. ",
        [
            ('Reading Comprehension',
             "Which of the following best states the author's central claim?",
             ['Scoring forecasters publicly helps less than its advocates expect, because it rewards caution, and what would change behaviour is rewarding interesting error instead', 'Forecasters should be scored against outcomes rather than against one another, and the profession would then become accurate', 'Consensus forecasts are valuable and should be published, since being wrong together damages nobody\'s reputation', 'Economic forecasting cannot improve until the public learns to discount all projections equally'],
             0,
             "The claim has two halves: accountability is a real but limited remedy, and the incentive that would actually work is the one nobody proposes. Only option one carries both. Option two is the remedy the author calls insufficient on its own; option three describes the state the author criticises; option four is a conclusion about the public that the passage never reaches."),
            ('Reading Comprehension',
             "As used in the passage, 'plausible in the present' most nearly means",
             ['believable to the people judging the forecast now', 'likely to be proved correct later', 'expressed in language a general reader can follow', 'consistent with the forecasts of the recent past'],
             0,
             "The phrase is set against 'accurate in the future': the contrast is between sounding credible to today's audience and turning out right. Option four is close but describes consensus-following, which the passage names separately."),
            ('Reading Comprehension',
             'The passage suggests that a forecaster who is right against the consensus is',
             ['praised once but not trusted afterwards', 'rewarded with more influence over the consensus', 'ignored because a single correct call proves nothing', 'more likely to repeat the correct call next time'],
             0,
             "The passage says such a forecaster 'is celebrated once and distrusted thereafter'. The other options either reverse the distrust or invent a belief about future performance."),
            ('Reading Comprehension',
             "Which of the following, if true, would most weaken the author's "
             "account of why forecasters follow the crowd, and with it the "
             "conclusion that the profession will keep producing consensus "
             "errors?",
             ['Clients judge a forecaster solely by how close the projection came to the outcome', "Clients prefer a forecaster whose numbers resemble other forecasters'", 'Forecasters are rarely dismissed for a single wrong projection', 'Forecasters earn more when their projections are quoted in the press'],
             0,
             'The author explains crowd-following as a career incentive: being wrong in company is safe. If clients scored forecasters only against outcomes, matching the crowd would buy nothing and the incentive would not operate. Options two and three state the incentive, and four gives a related reason to be quoted, not to conform.'),
            ('Reading Comprehension',
             'Which of the following does the passage NOT support, on the '
             'author\'s account?',
             ['A consensus forecast that proves wrong damages the reputations of the forecasters who made it', 'A forecast too wide to be disproved tends to score as accurate', 'Forecasters are judged against one another rather than against outcomes', 'A contrarian who turns out right is trusted less than one who never departed from the crowd'],
             0,
             "The passage says a forecaster who is wrong with everyone 'is never blamed at all'. The other three restate sentences in paragraphs one to three."),
            ('Reading Comprehension',
             'The remedy the author prefers is one that',
             ['would require institutions to accept a kind of failure they now punish', "has already been adopted by the profession's leading bodies", 'depends on forecasts being scored more often', 'would remove the incentive to publish forecasts at all'],
             0,
             "The final sentence calls it 'the one nobody proposes, because it is uncomfortable for the people who would have to adopt it'. That is an institutional reluctance to reward interesting failure, not a scoring change or a withdrawal from publishing."),
        ],
    ),
    # ---------------------------------------------------------------- set 5
    (
        "The case for repairing a machine rather than replacing it is "
        "usually put in environmental terms, and the environmental case "
        "is genuinely strong. The economic case is stronger, and it is "
        "made less often because it requires admitting something "
        "unflattering about how firms buy. A firm that replaces a "
        "machine does so once, in a decision made by one manager in one "
        "quarter. A firm that repairs it signs a series of small "
        "cheques, each of which must be justified separately, by "
        "different people, against a budget that is watched. Replacing "
        "is easier to approve than maintaining even when maintaining is "
        "cheaper over any horizon longer than the manager's tenure. "
        "This is not a story about stupidity. It is a story about "
        "accounting periods. A purchase is capitalised: it appears on "
        "the balance sheet as an asset and its cost is spread across "
        "the years that benefit from it. A repair is expensed: it lands "
        "in this year's costs in full, and this year's costs are the "
        "number the manager is measured on. The two outlays may be "
        "identical in total, but only one of them is visible as a cost "
        "in the year it is made. A rational manager optimising a "
        "measured number will prefer the option that keeps the number "
        "down, and the accounting rules have already decided which "
        "option that is. The consequences are not confined to the "
        "firm's own books. Machinery that is replaced rather than "
        "repaired leaves the second-hand market thin, which raises the "
        "price of used equipment, which makes repair less attractive to "
        "everyone who is not the original buyer, which thins the market "
        "further. The repair trade itself shrinks as the demand for it "
        "falls, so the skills that would make repair cheap disappear, "
        "and replacement becomes reasonable for a reason that the first "
        "firm never considered.\n\n"
        "Leasing looks like the compromise and is not one. It moves the "
        "machine off the balance sheet entirely, which removes the capitalised "
        "asset that made replacement attractive in the first place, and it "
        "buys the firm the right to keep using equipment it would never have "
        "repaired. The firm's measured costs fall, its reported assets fall, "
        "and the machine is maintained by whoever owns it -- usually the "
        "lessor, who has the repair trade's skills precisely because that is "
        "the business. Leasing works, in other words, by relocating the "
        "maintenance decision to a party whose accounting makes it "
        "visible.\n\n"
        "None of this is undone by telling "
        "managers to think long term. The incentive is built into the "
        "statements they are judged by, and until the statements "
        "change, the advice asks them to be worse at their jobs. What "
        "changes behaviour is a rule about what counts as an asset. ",
        [
            ('Reading Comprehension',
             "The author's primary purpose is to",
             ['identify an accounting cause for a business practice usually explained environmentally', 'argue that environmental arguments for repair are incorrect', 'show that managers who replace machinery are behaving irrationally', 'propose that second-hand machinery markets be regulated'],
             0,
             "The opening contrasts the usual environmental case with the stronger economic one and the rest of the passage explains it through accounting periods. Option two misreads 'genuinely strong' as incorrect; option three is explicitly denied."),
            ('Reading Comprehension',
             'According to the passage, a repair is harder to approve than a purchase partly because the repair',
             ['recurs as a series of separable outlays each needing its own justification', 'costs more in total over the life of the machine', 'requires approval from a more senior level of management', 'cannot be capitalised under any accounting rule'],
             0,
             "Paragraph one describes 'a series of small cheques, each of which must be justified separately, by different people'. The passage says maintaining can be cheaper, and says nothing about seniority."),
            ('Reading Comprehension',
             "The word 'expensed' as used in paragraph two means",
             ["charged in full against the current year's costs", 'removed from the balance sheet as worthless', "paid for out of a manager's discretionary budget", 'recorded as an asset and depreciated over time'],
             0,
             "The sentence contrasts expensing with capitalising, and defines it as landing 'in this year's costs in full'. Option four describes the capitalised treatment instead."),
            ('Reading Comprehension',
             'It can be inferred that the thinning of the second-hand market',
             ['makes replacement look reasonable for reasons unrelated to the original decision', 'is the main reason firms replace machinery in the first place', 'has no effect on firms that only ever buy new equipment', 'is reversed once repair skills become scarce'],
             0,
             "Paragraph three traces the loop and ends by saying replacement becomes 'reasonable for a reason that the first firm never considered'. The market's thinness is a consequence, not the original cause."),
            ('Reading Comprehension',
             'The author would most likely respond to the advice that managers should think long term by saying that',
             ['it asks them to act against the measure their performance is judged on', 'it is correct but rarely followed because managers are impatient', 'it would work if managers were trained in life-cycle costing', "it understates how much repair costs over a machine's life"],
             0,
             "The final paragraph says the advice 'asks them to be worse at their jobs' because the incentive is in the statements. The passage locates the problem in measurement, not in patience or training."),
            ('Reading Comprehension',
             "How does the passage connect accounting convention to the decision "
             "between repairing and replacing?",
             ['They decide which of two equal outlays appears as a cost this year, and so shape the choice between them', 'They are neutral and only record decisions managers have already made', 'They systematically overstate the cost of new machinery', 'They are the only factor in the decision to replace machinery'],
             0,
             "The passage says 'the accounting rules have already decided which option that is'. It does not claim rules are the sole factor, only that they settle which option looks cheap in the measured year."),
        ],
    ),
]
