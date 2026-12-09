"""A third reading passage per paper, so the verbal section reads 3 x 6.

The 2025 and 2026 papers each carried three passages of six questions; the
builder here carried two, which is the single largest gap between these mocks
and the paper it imitates. The missing eighteen questions cannot come from the
bank — every complete six-question passage in it already belongs to a
previous-year paper — so they are written here.

The passages follow the shape the paper's own passages have: a non-fiction
argument of 380-460 words with a thesis, a concession that costs the author
something, and a closing move that turns on a distinction the concession
created. The questions cover the six kinds the paper actually asks — main idea,
inference, tone, the function of a specific sentence, what the author would
agree with, and application — and no two options differ only by strength of
wording, which is a defect the bank's own audit flags elsewhere.

Passage themes are the ones the 2026 paper used: animal behaviour, online
argument, and water/infrastructure. Each is an argument rather than a report, so
"the author's purpose" has something to be about.

Run: python3 tools/indore_mocks/varc_rc_extra.py
"""
from __future__ import annotations

# --------------------------------------------------------------------------- #
# paper 3 (mock 03)
# --------------------------------------------------------------------------- #

PASSAGE_3A = (
    "For most of the twentieth century, the study of animal behaviour was "
    "organised around a single question: is the animal conscious? The "
    "behaviourists answered by refusing to ask, on the grounds that consciousness "
    "cannot be observed and a science cannot be built on what cannot be observed. "
    "That refusal was productive for a while. It produced accounts of learning, "
    "of conditioning, of navigation, that have survived every later revision. But "
    "it also produced a habit of describing animals in the passive voice, as "
    "though the interesting thing about a bird finding its way home were the "
    "mechanism rather than the bird.\n\n"
    "The habit is now under pressure from an unexpected direction. Ethologists "
    "studying play in young mammals kept recording behaviour that made no sense "
    "as practice for anything: puppies chasing a ball they cannot catch, ravens "
    "sliding down a roof and climbing back to slide again. The behaviourists' "
    "categories had no place to put it, because play is expensive — it burns "
    "energy, it makes noise, it attracts predators — and natural selection is "
    "not usually kind to expense without a return. The most economical "
    "explanation, awkwardly, is that the animals are enjoying themselves, and "
    "enjoyment is not a mechanism.\n\n"
    "I do not want to overstate the case. Nothing in the play literature shows "
    "that a raven has a concept of fun, and the temptation to translate an "
    "animal's behaviour into the nearest human feeling is exactly the error the "
    "behaviourists were right to resist. What the literature does show is "
    "narrower and more interesting: that a vocabulary built to exclude inner "
    "states had begun to produce descriptions that were less accurate than the "
    "vocabulary it replaced. A raven that slides down a roof and climbs back to "
    "do it again is not well described as engaging in a locomotor pattern with "
    "no adaptive function. It is also not well described as happy. What it is, "
    "is doing something for its own sake, and our language for that is thin "
    "because our science spent a century deciding it did not exist.\n\n"
    "The practical consequence is a change in what counts as a datum. If play "
    "is expensive, then its frequency is a fact about the animal's condition, "
    "not a curiosity: an animal that stops playing is an animal under stress, "
    "and that observation now does real work in welfare assessment and in "
    "zoos. The behaviourists would have accepted the observation and denied "
    "themselves the inference. That is the cost of a method that buys its "
    "rigour by narrowing its subject, and it is worth naming precisely, "
    "because the same bargain is being struck today in laboratories studying "
    "pain in fish and in insects, where the observable facts are agreed and "
    "the argument is entirely about which descriptions are permitted."
)

RC_3A = [
    {
        "passage": PASSAGE_3A,
        "topic": "Reading Comprehension",
        "prompt": "Which of the following best states what the passage is "
                  "chiefly concerned with?",
        "options": [
            "proving that ravens and puppies experience enjoyment in the same way "
            "human beings do.",
            "showing how a method's refusal to describe inner states eventually "
            "produced worse descriptions than the ones it replaced.",
            "explaining why natural selection does not favour expensive behaviour "
            "in young animals.",
            "arguing that the behaviourist school produced no lasting scientific "
            "results.",
        ],
        "answer": 1,
        "explanation": (
            "The passage's spine is the bargain described in the last paragraph: a "
            "method that buys rigour by narrowing its subject, until its "
            "descriptions become less accurate than the vocabulary it rejected. "
            "A is explicitly refused — 'nothing in the play literature shows that "
            "a raven has a concept of fun'. C is a premise the argument uses, not "
            "its subject. D is contradicted: the passage credits behaviourism with "
            "accounts of learning and navigation that 'have survived every later "
            "revision'."),
        "shortcut": "The last paragraph usually names the thesis; here it does so "
                    "explicitly with 'the cost of a method'.",
        "trap": "A is the liveliest idea in the passage and the one the author "
                "spends a paragraph refusing.",
    },
    {
        "passage": PASSAGE_3A,
        "topic": "Reading Comprehension",
        "prompt": "The author describes the behaviourists' refusal to ask about "
                  "consciousness as 'productive for a while' because",
        "options": [
            "it was the only way to keep animals out of laboratories.",
            "it generated findings that later work has not overturned.",
            "it ended a long period in which animal behaviour had not been studied "
            "at all.",
            "it forced researchers to abandon the passive voice in their writing.",
        ],
        "answer": 1,
        "explanation": (
            "The next sentence gives the reason: accounts of learning, "
            "conditioning and navigation 'that have survived every later "
            "revision'. The author's objection is to what the method cost, not to "
            "what it achieved. B is not claimed anywhere; C is not claimed; D "
            "inverts the passage, which says the refusal produced the passive "
            "habit rather than ending it."),
        "shortcut": "'X for a while, but' means X is being credited before it is "
                    "qualified — look for the credit right after.",
        "trap": "D is tempting because the passive voice is criticised, but the "
                "passage says the method caused that habit.",
    },
    {
        "passage": PASSAGE_3A,
        "topic": "Reading Comprehension",
        "prompt": "The author's attitude to the play literature is best described as",
        "options": [
            "enthusiastic endorsement of its methods and conclusions.",
            "careful approval of its findings combined with resistance to the "
            "inference it invites.",
            "dismissive, on the grounds that enjoyment cannot be measured.",
            "neutral, since the passage reports the debate without taking a side.",
        ],
        "answer": 1,
        "explanation": (
            "The author accepts the finding ('what the literature does show') and "
            "then refuses the natural next step: 'the temptation to translate an "
            "animal's behaviour into the nearest human feeling is exactly the "
            "error the behaviourists were right to resist'. That is approval plus "
            "a boundary, not endorsement or dismissal. D is wrong because the "
            "author does take a side, several times."),
        "shortcut": "When an author both credits a field and refuses its "
                    "conclusion, the attitude is qualified approval.",
        "trap": "D sounds neutral because the author refuses to call the raven "
                "happy, but refusing an inference is itself a position.",
    },
    {
        "passage": PASSAGE_3A,
        "topic": "Reading Comprehension",
        "prompt": "The sentence 'A raven that slides down a roof and climbs back "
                  "to do it again is not well described as engaging in a "
                  "locomotor pattern with no adaptive function' functions in the "
                  "passage to",
        "options": [
            "supply the empirical evidence that ravens play.",
            "show that a technical description can be less accurate than the "
            "ordinary one it replaced.",
            "concede that the behaviourists were right about inner states.",
            "introduce the argument of the final paragraph about welfare.",
        ],
        "answer": 1,
        "explanation": (
            "The sentence sits between the two descriptions it is comparing, and "
            "the paragraph's claim is that the vocabulary built to exclude inner "
            "states 'produced descriptions that were less accurate than the "
            "vocabulary it replaced'. The sentence is that claim made concrete. "
            "A is wrong — the evidence is earlier and the sentence is evaluative; "
            "C reverses the concession; D overstates a link to a paragraph that "
            "turns on welfare assessment."),
        "shortcut": "A sentence that names a description and calls it 'not well "
                    "described' is making a point about description.",
        "trap": "A is plausible because the sentence mentions a raven, but the "
                "raven has already been described two sentences earlier.",
    },
    {
        "passage": PASSAGE_3A,
        "topic": "Reading Comprehension",
        "prompt": "Which of the following would the author be most likely to "
                  "agree with?",
        "options": [
            "A method that excludes a category of evidence should be judged by "
            "the quality of the descriptions it produces.",
            "Any behaviour that cannot be measured is not a proper subject for "
            "science.",
            "Animals that show no play behaviour are in good health.",
            "The behaviourists were mistaken about learning and conditioning.",
        ],
        "answer": 0,
        "explanation": (
            "The whole passage applies that test: the behaviourist vocabulary is "
            "judged by whether its descriptions are accurate, and found wanting. "
            "B is the position the passage is arguing against; C inverts the "
            "final paragraph, which says an animal that stops playing is under "
            "stress; D is contradicted by 'have survived every later revision'."),
        "shortcut": "An 'agree with' question usually asks for the passage's own "
                    "criterion applied one step out.",
        "trap": "D looks like agreement because the author criticises the "
                "behaviourists, but the criticism is about scope, not findings.",
    },
    {
        "passage": PASSAGE_3A,
        "topic": "Reading Comprehension",
        "prompt": "The final paragraph's reference to 'pain in fish and in "
                  "insects' serves to",
        "options": [
            "argue that fish and insects are conscious.",
            "show that the same methodological bargain is being struck in current "
            "research.",
            "suggest that welfare rules for zoos are inconsistent.",
            "admit that the play literature has been superseded.",
        ],
        "answer": 1,
        "explanation": (
            "The sentence is explicit: 'the same bargain is being struck today'. "
            "The examples are there to show the pattern recurs where observable "
            "facts are agreed and only the permitted descriptions are in dispute. "
            "A goes further than the passage; C is a detail the passage does not "
            "raise; D is not claimed."),
        "shortcut": "'The same ... today' introduces an analogy, and the analogy's "
                    "job is the pattern, not the new case.",
        "trap": "A is exactly the inference the passage declines to make, which "
                "is why the phrase 'the argument is entirely about which "
                "descriptions are permitted' is there.",
    },
]

# --------------------------------------------------------------------------- #
# paper 4 (mock 04)
# --------------------------------------------------------------------------- #

PASSAGE_4A = (
    "Every few years someone announces that the internet has destroyed public "
    "argument. The claim is usually supported by a comparison between the "
    "comment section and the letters page, and the comparison is almost always "
    "rigged. A letters page is a curated selection: an editor chose twelve "
    "letters from four hundred, and the twelve are the ones that could be "
    "printed without a lawyer. The comment section is the four hundred, "
    "unedited, which is why it looks worse. It is not evidence that people have "
    "become more abusive; it is evidence that we are now able to see what we "
    "were previously protected from.\n\n"
    "That correction is worth making, and it is also insufficient, because it "
    "treats the change as one of visibility. Something about scale does change "
    "the nature of the thing. In a room of thirty, a claim that is obviously "
    "false is contradicted by someone who knows the speaker, and the correction "
    "is cheap because it costs nothing socially to make it. In a room of three "
    "hundred thousand, the same claim can be met with silence, or with "
    "agreement, or with a volume of abuse that makes the correction not worth "
    "the trouble. The mechanism is not that people are worse. It is that the "
    "audience can no longer tell who is speaking to whom, and a norm that "
    "depends on being seen by people who will see you again does not survive "
    "the loss of that condition.\n\n"
    "I do not think the remedy is a smaller internet, and the people who "
    "propose one are usually proposing to return the letters page to the "
    "editor. The more interesting remedies are attempts to restore the "
    "condition rather than the size: persistent identity, so that a speaker "
    "carries a reputation between conversations; small bounded forums where "
    "the participants are known to one another; and, most contentiously, "
    "moderation that is transparent about its judgments rather than evenly "
    "applied. Each of these is a way of making the audience legible again.\n\n"
    "The objection to all of them is the same, and it is serious. Every "
    "mechanism that makes people accountable to an audience also makes them "
    "afraid of it, and the speakers most afraid are rarely the ones who most "
    "need restraining. Anonymous speech has been a protection for the "
    "powerless for as long as there has been publishing; the pamphleteer who "
    "signed nothing was not a coward. So the question is not whether to "
    "restore accountability but to whom: accountability to the people in the "
    "room, which is what a small forum gives you, is a different thing from "
    "accountability to the platform, which is what a reputation score gives "
    "you, and only one of those is a public good."
)

RC_4A = [
    {
        "passage": PASSAGE_4A,
        "topic": "Reading Comprehension",
        "prompt": "The author's main purpose is to",
        "options": [
            "establish that online abuse is no worse than the abuse that "
            "preceded it, and stop there, since the letters page shows that "
            "the problem is older than the technology being blamed for it.",
            "reject the standard comparison between comment sections and "
            "letters pages, then argue that scale changes argument in a way "
            "that correction alone does not answer.",
            "recommend smaller internet forums as the remedy for abusive "
            "argument, on the grounds that a room full of people who know one "
            "another corrects itself without needing a moderator to do it.",
            "defend anonymous speech against proposals for persistent "
            "identity, because a reputation score attached to a real name "
            "silences the people least able to risk one.",
        ],
        "answer": 1,
        "explanation": (
            "The passage moves in two steps, and the second paragraph says so "
            "explicitly: the visibility correction 'is worth making, and it is "
            "also insufficient'. B names both steps. A stops at the first step; "
            "C is a remedy the author explicitly declines ('I do not think the "
            "remedy is a smaller internet'); D names one strand of the closing "
            "objection rather than the purpose."),
        "shortcut": "A 'that is worth making, and it is also insufficient' "
                    "sentence is the author telling you the structure.",
        "trap": "C is the most quotable position in the passage and is the one "
                "the author disowns.",
    },
    {
        "passage": PASSAGE_4A,
        "topic": "Reading Comprehension",
        "prompt": "The comparison with the letters page is described as 'rigged' "
                  "because",
        "options": [
            "letters pages were written by professional journalists.",
            "the letters were selected and edited while the comments were not.",
            "letters pages refused to print any abusive letters at all.",
            "comment sections contain more readers than letters pages ever did.",
        ],
        "answer": 1,
        "explanation": (
            "The passage gives the mechanism in the next two sentences: twelve "
            "chosen from four hundred, printable without a lawyer, against the "
            "unedited four hundred. B is that contrast. A is not claimed; C is "
            "stronger than the passage, which says only that the selection was "
            "printable; D confuses the number of readers with the basis of the "
            "comparison."),
        "shortcut": "'Rigged' means the two things are not like for like — look "
                    "for the asymmetry the next sentence spells out.",
        "trap": "D is true and irrelevant: scale is the passage's subject, but not "
                "the reason the comparison is unfair.",
    },
    {
        "passage": PASSAGE_4A,
        "topic": "Reading Comprehension",
        "prompt": "According to the passage, what fails when the audience grows "
                  "too large?",
        "options": [
            "the willingness of experts to correct false claims",
            "the accuracy of the claims people make",
            "a norm that depends on being seen by people who will see you again",
            "the ability of platforms to moderate content",
        ],
        "answer": 2,
        "explanation": (
            "The second paragraph ends on exactly this: 'a norm that depends on "
            "being seen by people who will see you again does not survive the "
            "loss of that condition'. C is nearly a quotation. A is a symptom the "
            "author explains rather than the thing that fails; B is explicitly "
            "denied ('the mechanism is not that people are worse'); D is not "
            "discussed."),
        "shortcut": "For an 'according to the passage' question, look for the "
                    "sentence that states a mechanism.",
        "trap": "A is the observable symptom, and the question asks what fails, "
                "not what is seen.",
    },
    {
        "passage": PASSAGE_4A,
        "topic": "Reading Comprehension",
        "prompt": "The author's attitude towards persistent identity and "
                  "transparent moderation is",
        "options": [
            "unqualified support, since both restore accountability.",
            "opposition, since both punish anonymous speakers.",
            "interest in them as remedies, with a reservation that they make "
            "some speakers afraid.",
            "indifference, since neither addresses the problem of scale.",
        ],
        "answer": 2,
        "explanation": (
            "The third paragraph proposes them as 'attempts to restore the "
            "condition'; the fourth opens with 'the objection to all of them is "
            "the same, and it is serious'. That is interest plus a stated "
            "reservation. A ignores the fourth paragraph; B converts a "
            "reservation into opposition; D is contradicted by the third "
            "paragraph's argument that they do address scale."),
        "shortcut": "A paragraph that proposes and a paragraph that objects means "
                    "qualified support, not endorsement.",
        "trap": "A is easy to reach from the third paragraph alone, which is why "
                "the fourth paragraph exists.",
    },
    {
        "passage": PASSAGE_4A,
        "topic": "Reading Comprehension",
        "prompt": "The distinction drawn at the end of the passage is between",
        "options": [
            "anonymous and signed speech, and the different kinds of courage "
            "each of them asks of the person doing the speaking.",
            "accountability to the people in the room and accountability to the "
            "platform.",
            "small forums and large ones, where the first can police itself "
            "and the second can only be policed from outside.",
            "the powerless and the powerful, since only one of the two can "
            "afford to be held to a reputation score.",
        ],
        "answer": 1,
        "explanation": (
            "The last sentence draws precisely that line and says 'only one of "
            "those is a public good'. A and D are the terms of the objection "
            "rather than the distinction that resolves it; C is the remedy the "
            "author has already declined."),
        "shortcut": "The final clause of an argument passage usually names the "
                    "distinction the whole piece was built to reach.",
        "trap": "A names the tension the passage raises; the passage resolves it "
                "by distinguishing two kinds of accountability instead.",
    },
    {
        "passage": PASSAGE_4A,
        "topic": "Reading Comprehension",
        "prompt": "Which claim would the author of the passage be most likely to "
                  "dispute?",
        "options": [
            "The comment section shows us behaviour that was always present and "
            "previously hidden.",
            "A norm is easier to sustain among people who expect to meet again.",
            "Anonymous publishing has sometimes protected people without power.",
            "Making speakers accountable always produces better public argument.",
        ],
        "answer": 3,
        "explanation": (
            "'Always' is the tell: the passage argues that accountability to a "
            "platform is not a public good, so it cannot hold that accountability "
            "always improves argument. A, B and C are all claims the passage "
            "makes or endorses in its own words."),
        "shortcut": "In a 'most likely to dispute' question, find the option whose "
                    "absolute word the passage has already qualified.",
        "trap": "A sounds like the passage's own correction of the doom-mongers, "
                "which is exactly why it cannot be the disputed claim.",
    },
]

# --------------------------------------------------------------------------- #
# paper 5 (mock 05)
# --------------------------------------------------------------------------- #

PASSAGE_5A = (
    "The case for charging households for water by volume rests on a comparison "
    "that is almost never stated. We meters electricity and gas, the argument "
    "goes, and nobody objects; water is a resource like any other, and pricing "
    "it is how a scarce thing is allocated. The comparison is attractive and "
    "misleading, because electricity is consumed once and water is used and "
    "returned. A metered household that takes three hundred litres a day does "
    "not destroy three hundred litres; it returns most of them to a river, a "
    "field or a treatment plant, where the next user finds them. What the meter "
    "measures is throughput, not consumption, and the two are not the same "
    "quantity.\n\n"
    "This matters because the failure modes are different. An electricity "
    "shortage is a shortage of generating capacity, and the response that works "
    "is to use less. A water shortage, in most of the places that have one, is a "
    "shortage of storage and of distribution — of the dam that is not full and "
    "the pipe that leaks a third of what it carries. Telling households to take "
    "shorter showers addresses neither, and it has a political function that is "
    "worth naming: it makes the shortage a matter of private virtue, which is "
    "cheap to enforce and impossible to hold anyone accountable for.\n\n"
    "None of which means meters are useless. Where a city's problem really is "
    "peak demand — the hour when everyone draws at once and the pressure falls "
    "at the end of the line — a tariff that shifts some of that draw is a "
    "precise instrument, and the evidence from cities that have tried it is "
    "respectable. The instrument is precise because it targets an hour, not a "
    "volume, and the mistake is to reach for it when the problem is a pipe.\n\n"
    "There is a second cost, and it is distributional. Water demand is not very "
    "responsive to price at the volumes households actually use, which is why "
    "tariffs tend to be set high enough to hurt before they change anything. A "
    "charge that is designed to change behaviour therefore falls hardest on the "
    "households with the least room to change it, and the revenue it raises is "
    "usually not returned to them. The design that avoids this is dull and "
    "well known: a free or near-free allowance for essential use, and a steep "
    "charge above it. It is dull because it works, and it is unpopular with "
    "utilities because it raises less money than the alternative."
)

RC_5A = [
    {
        "passage": PASSAGE_5A,
        "topic": "Reading Comprehension",
        "prompt": "The passage's central argument is that",
        "options": [
            "household water meters should be abolished because water is not "
            "like electricity.",
            "charging for water by volume misapplies an electricity analogy, and "
            "is precise only where the problem is peak demand rather than supply.",
            "domestic water use is too small a share of total demand to be worth "
            "pricing.",
            "utilities should be required to return metering revenue to "
            "households.",
        ],
        "answer": 1,
        "explanation": (
            "The argument is a qualified one: the analogy fails because water is "
            "returned rather than consumed, so the meter measures throughput; and "
            "metering is a precise instrument only against peak demand. B states "
            "both halves. A is the absolutist version the author declines, "
            "conceding in the third paragraph that 'meters are useless' is not "
            "the claim. C is not argued. D is a design recommendation in the last "
            "paragraph, not the central argument."),
        "shortcut": "The concessive third paragraph tells you the thesis is "
                    "qualified — choose the option that keeps the qualification.",
        "trap": "A is what the first two paragraphs seem to build toward, and the "
                "third paragraph exists to prevent it.",
    },
    {
        "passage": PASSAGE_5A,
        "topic": "Reading Comprehension",
        "prompt": "The statement that 'what the meter measures is throughput, not "
                  "consumption' matters to the argument because",
        "options": [
            "it shows that metered households use more water than unmetered ones.",
            "it establishes that the quantity being priced is not the quantity "
            "that is scarce.",
            "it proves that water treatment is unnecessary.",
            "it explains why water is cheaper than electricity.",
        ],
        "answer": 1,
        "explanation": (
            "The paragraph's point is that most of the water returns and is found "
            "by the next user, so the meter prices a flow rather than a "
            "disappearance. That is what makes the analogy to electricity fail: "
            "the thing being priced is not the thing being lost. A and D are not "
            "claimed; C is not claimed and is absurd given the passage's "
            "reference to treatment plants."),
        "shortcut": "Ask what the distinction is doing in the argument, not what "
                    "it says about water.",
        "trap": "A sounds like a natural consequence of metering and is not in the "
                "passage at all.",
    },
    {
        "passage": PASSAGE_5A,
        "topic": "Reading Comprehension",
        "prompt": "The author describes the 'shorter showers' advice as having 'a "
                  "political function' in order to",
        "options": [
            "recommend shorter showers as a complement to metering, since "
            "the infrastructure cannot be rebuilt quickly enough to help.",
            "suggest that the advice is effective but badly communicated, and "
            "that a clearer message would raise the take-up among households.",
            "point out that it shifts responsibility onto individuals and away "
            "from the infrastructure that is actually failing.",
            "show that households use more water than industry, and so are the "
            "obvious place for a regulator to begin asking for savings.",
        ],
        "answer": 2,
        "explanation": (
            "The sentence continues 'it makes the shortage a matter of private "
            "virtue, which is cheap to enforce and impossible to hold anyone "
            "accountable for'. C is that claim in the passage's own terms. A "
            "inverts it — the advice is criticised, not recommended; B concedes "
            "effectiveness the passage denies; D is not in the passage."),
        "shortcut": "'Political function' is a hint that the author is describing "
                    "an effect on blame rather than on water.",
        "trap": "B is a reasonable-sounding defence of the advice, and the passage "
                "is not making it.",
    },
    {
        "passage": PASSAGE_5A,
        "topic": "Reading Comprehension",
        "prompt": "Which situation would the author regard as an appropriate use "
                  "of a volume-based tariff?",
        "options": [
            "A city whose reservoir has fallen to a third of capacity because of "
            "low rainfall.",
            "A city where a third of the water in the mains is lost to leaks.",
            "A city where pressure collapses at the end of the line every evening "
            "at seven.",
            "A city that needs to raise revenue for a new treatment plant.",
        ],
        "answer": 2,
        "explanation": (
            "The third paragraph licenses the tariff precisely for peak demand: "
            "'the hour when everyone draws at once and the pressure falls at the "
            "end of the line', targeted 'at an hour, not a volume'. C is that "
            "case. A and B are the storage and distribution failures the passage "
            "says the tariff does not address; D is revenue, which the passage "
            "treats as the motive that produces the bad design."),
        "shortcut": "The passage names the condition under which its own "
                    "objection does not apply — apply that test to each option.",
        "trap": "B is the most obviously wasteful situation in the list, and the "
                "passage says a tariff does nothing about a leaking pipe.",
    },
    {
        "passage": PASSAGE_5A,
        "topic": "Reading Comprehension",
        "prompt": "The author's tone in the final paragraph is best described as",
        "options": [
            "resigned to the impossibility of fair water pricing.",
            "technical and neutral, reporting the findings of studies.",
            "critical of a known better design being passed over for financial "
            "reasons.",
            "enthusiastic about the revenue that tariffs can raise.",
        ],
        "answer": 2,
        "explanation": (
            "The paragraph recommends the allowance-plus-steep-charge design, "
            "calls it 'dull because it works', and ends by naming why utilities "
            "prefer the alternative — that it raises less money. That is a "
            "criticism of a choice, not resignation. A is contradicted by the "
            "recommendation; B ignores evaluative language ('dull because it "
            "works'); D reverses the last clause."),
        "shortcut": "Tone questions turn on evaluative adjectives: 'dull because "
                    "it works' is praise with a complaint attached.",
        "trap": "A sounds like the passage's pessimism about politics, but the "
                "author ends by recommending a specific design.",
    },
    {
        "passage": PASSAGE_5A,
        "topic": "Reading Comprehension",
        "prompt": "The claim that water demand is 'not very responsive to price' "
                  "supports which conclusion in the passage?",
        "options": [
            "That tariffs should be set low enough to be fair, since a price "
            "that hurts is a price that the poorest households cannot avoid.",
            "That a tariff designed to change behaviour must be painful, and so "
            "falls hardest on those least able to change.",
            "That households do not understand their bills, which is why price "
            "signals fail to change how much water they use.",
            "That metering should be replaced by a flat charge, which would at "
            "least treat every household in the same way.",
        ],
        "answer": 1,
        "explanation": (
            "The sentence continues directly: tariffs 'tend to be set high enough "
            "to hurt before they change anything', and the burden falls on "
            "households 'with the least room to change it'. B is that chain. A "
            "contradicts the mechanism the passage describes; C is not claimed; D "
            "is not proposed."),
        "shortcut": "When an option is followed by 'which is why', the conclusion "
                    "is in the next clause.",
        "trap": "A sounds like the fairer alternative, and the passage's actual "
                "fix is an allowance, not a lower tariff.",
    },
]


def extra_rc(paper: int):
    """Six more reading questions, with their passage, for one paper.

    `paper` is the written-set number (1, 2 or 3), not the build number: papers
    1 and 4 share set A, 2 and 5 share set B, and 3 keeps set C. Pairing them
    that way is what lets five papers print without repeating a stem.
    """
    return {1: RC_3A, 2: RC_4A, 3: RC_5A}[paper]


if __name__ == "__main__":  # pragma: no cover
    for paper in (1, 2, 3):
        block = extra_rc(paper)
        assert len(block) == 6, len(block)
        passages = {q["passage"] for q in block}
        assert len(passages) == 1, "the six must share one passage"
        wc = len(passages.pop().split())
        for q in block:
            assert len(q["options"]) == 4 and len(set(q["options"])) == 4, q["prompt"]
            assert 0 <= q["answer"] < 4
        print(f"paper {paper}: 6 questions on a {wc}-word passage, options distinct")
