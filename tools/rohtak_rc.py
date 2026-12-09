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
]
