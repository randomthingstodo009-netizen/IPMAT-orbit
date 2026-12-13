/*
 * ORBIT VARC SECTIONALS — 09 and 10, built to the measured Indore pattern.
 *
 * WHAT THIS ADDS
 * --------------
 * Sectionals 07 and 08 (src/varc-sectionals-latest.js) were the first pair built
 * to the 2025-26 composition rather than the older 2022-24 one. Two papers is a
 * thin shelf for a section that changed shape in a single year, so this file
 * adds a second pair on the same measured envelope, with different passage
 * kinds and different standalone blocks so that a candidate working through all
 * four gets four genuinely different papers rather than four variations of one.
 *
 * THE TARGET IS COMPUTED, NOT REMEMBERED
 * --------------------------------------
 * `tools/verify_varc_latest.py` re-derives the composition of the real 2025 and
 * 2026 Indore VARC sections out of the bank on every run, and the tolerance is
 * one item per block because the real paper is itself one sample. Measured
 * today, with `tools/indore_pyq_analysis.py`:
 *
 *                                  2025    2026   paper 09   paper 10
 *     Reading Comprehension          12      12      12         12
 *     Completion                     11      10      11         10
 *     Conversation Analysis           6       6       6          6
 *     Para Jumbles (typed)            5       5       5          5
 *     Sentence Correction             5       5       5          5
 *     Vocabulary in Context           6       3       6          3
 *     Idioms & Phrases                0       4       0          4
 *     ------------------------------------------------  --------  --------
 *     Vocabulary share              13.3%   15.6%   13.3%      15.6%
 *
 * Paper 09 reproduces the 2025 paper item for item; paper 10 reproduces the
 * 2026 paper. The two years differ in exactly one place -- 2025 sets six
 * vocabulary-in-context items and no idioms, 2026 sets three and four -- and
 * that difference is the reason these are two papers rather than one printed
 * twice. Both sit well under the 20% vocabulary ceiling that separates this
 * pattern from the 2022-24 one, where vocabulary was 44% of the section.
 *
 * THE SHAPE OF A PAPER
 * --------------------
 * 45 slots in 40 minutes, one locked section, every slot at +4 / -1 with no
 * exemption for the typed items:
 *
 *     two reading passages of six questions each        (12)
 *     one host-guest dialogue of six questions          (6)
 *     twenty-seven standalone items                     (27)
 *       of which five are typed para-jumbles
 *
 * The dialogue's six questions are all conversation analysis, because that is
 * what both real papers do with theirs. The jumbles are typed -- a numbered
 * stack answered with the digits of that numbering -- because that is the form
 * the real section uses and the form our renderer already implements.
 *
 * WHERE THE DIFFICULTY COMES FROM
 * -------------------------------
 * In this section difficulty is not passage length; it is what the question asks
 * you to do with the passage. A retrieval item ("the narrator says the dogs did
 * X") is answered by finding one clause. The questions here are dominated by
 * whole-passage work: the author's qualification, an EXCEPT, which observation
 * supports a claim, the function of a paragraph, and tone items where one option
 * is the author's own concession reworded as though it were the thesis. Each key
 * is anchored to a sentence reproduced verbatim in `evidence`, so a probe can
 * check that the evidence is a quotation from the passage and not a paraphrase.
 *
 * Length cueing is controlled rather than inherited. If the key is the longest
 * option a candidate who knows nothing outscores one who knows a little, so the
 * four options in each item are written to comparable length and
 * `tools/varc_mcq_audit.js` measures every paper against the 2025-26 pair.
 *
 * WHAT IS NOT CLAIMED
 * -------------------
 * No item here is a previous-year question, and the passages are on topics no
 * Indore paper has used. What is matched is the composition, which is
 * measurable, and the reading task, which is described above.
 */
(function () {
  var DATA = window.ORBIT_MOCK_DATA;
  if (!DATA) return; // built after mock-data.js; absent only in a partial build

  var GROUP = 'IPMAT Indore VARC — 2025–26 pattern';

  /* ---------------------------------------------------------------------
   * The papers. 45 slots each, in the order the real section runs them.
   * ------------------------------------------------------------------- */
  var PAPERS = [
    {
      id: 'sec-varc-indore-09',
      title: 'Sectional VARC 09 — Birdcall, Bus Queues & Restitution',
      subtitle: 'How naming shapes what is noticed, why an average hides a queue, and who owns an object dug up abroad',
      note: 'Built to the 2025 Indore composition: 2 reading passages of 6, one host–guest dialogue of 6 conversation-analysis items, 27 standalone items including 5 typed para-jumbles. 45 questions in 40 minutes, every one at +4 / −1 including the five typed para-jumbles. Vocabulary is 13% of this paper, not the 40% the older papers carried.',
      shelf: 'exam',
      mix: 'latest',
      pattern: 'indore-2025',
      group: GROUP,
      durationMin: 40,
      ids: [
        'vnc3-p1a', 'vnc3-p1b', 'vnc3-p1c', 'vnc3-p1d', 'vnc3-p1e', 'vnc3-p1f',
        'vnc3-p2a', 'vnc3-p2b', 'vnc3-p2c', 'vnc3-p2d', 'vnc3-p2e', 'vnc3-p2f',
        'vnc3-d1', 'vnc3-d2', 'vnc3-d3', 'vnc3-d4', 'vnc3-d5', 'vnc3-d6',
        'vnc3-c01', 'vnc3-c02', 'vnc3-c03', 'vnc3-c04', 'vnc3-c05', 'vnc3-c06',
        'vnc3-c07', 'vnc3-c08', 'vnc3-c09', 'vnc3-c10', 'vnc3-c11',
        'vnc3-s01', 'vnc3-s02', 'vnc3-s03', 'vnc3-s04', 'vnc3-s05',
        'vnc3-v01', 'vnc3-v02', 'vnc3-v03', 'vnc3-v04', 'vnc3-v05', 'vnc3-v06',
        'vnc3-j1', 'vnc3-j2', 'vnc3-j3', 'vnc3-j4', 'vnc3-j5'
      ]
    },
    {
      id: 'sec-varc-indore-10',
      title: 'Sectional VARC 10 — Frictionless Examples, Language Domains & Recommendation',
      subtitle: 'What a textbook example assumed, why a language can survive its speakers, and what a recommendation engine narrows',
      note: 'The second paper on the 2025–26 composition, with a different balance inside the same envelope: 10 completion items against paper 09’s 11, and 4 idioms against its none. 45 questions in 40 minutes, 40 MCQ and 5 typed para-jumbles, every one at +4 / −1.',
      shelf: 'exam',
      mix: 'latest',
      pattern: 'indore-2026',
      group: GROUP,
      durationMin: 40,
      ids: [
        'vnc4-p1a', 'vnc4-p1b', 'vnc4-p1c', 'vnc4-p1d', 'vnc4-p1e', 'vnc4-p1f',
        'vnc4-p2a', 'vnc4-p2b', 'vnc4-p2c', 'vnc4-p2d', 'vnc4-p2e', 'vnc4-p2f',
        'vnc4-d1', 'vnc4-d2', 'vnc4-d3', 'vnc4-d4', 'vnc4-d5', 'vnc4-d6',
        'vnc4-c01', 'vnc4-c02', 'vnc4-c03', 'vnc4-c04', 'vnc4-c05', 'vnc4-c06',
        'vnc4-c07', 'vnc4-c08', 'vnc4-c09', 'vnc4-c10',
        'vnc4-s01', 'vnc4-s02', 'vnc4-s03', 'vnc4-s04', 'vnc4-s05',
        'vnc4-v01', 'vnc4-v02', 'vnc4-v03',
        'vnc4-i01', 'vnc4-i02', 'vnc4-i03', 'vnc4-i04',
        'vnc4-j1', 'vnc4-j2', 'vnc4-j3', 'vnc4-j4', 'vnc4-j5'
      ]
    }
  ];

  var BANK = {};
  var added = 0;

  function add(q) {
    if (!q || !q.id) throw new Error('VARC Indore: an item has no id');
    if (BANK[q.id]) throw new Error('VARC Indore: duplicate id ' + q.id);
    BANK[q.id] = q;
    added += 1;
  }

  /* =====================================================================
   * PAPER 09 — passage A: naming what you hear
   * =================================================================== */

  var P9A = [
    "The first thing my grandmother taught me about birds was that you do not see them, you hear them and then decide what you saw. We would stand at the edge of her plot before the light was useful, and she would say, listen, that is a spotted dove, and by the time I had found it in the branches her attention had already moved to something else. For a fortnight I could not tell a dove from a drongo and said so. She was unimpressed. Nobody tells them apart by looking, she said; you learn the sound and the sound tells you where to look.",
    "I have thought about that sentence for thirty years, because it is not only about birds. She was teaching me a method in which the label arrives before the evidence and then directs the search, and for a long time I assumed that this was a shortcut a proper naturalist would outgrow. The proper method, I had read, was the opposite: observe patiently, record what you see, and only afterwards ask what it might be. Every field guide I owned opened with a warning against deciding too early.",
    "The trouble with that advice is that unaided observation is not actually possible for very long. A person standing in a wood without a category does not see more; she sees a green blur and then stops seeing it, because the eye cannot hold what the mind has no slot for. The categories are what make the wood legible. My grandmother heard a dove because she had a dove to hear, and the alternative was not purity of perception but a fortnight of indistinguishable noise, which is exactly what I experienced.",
    "What she was careful about, and what the field guides are right about, is the difference between a label that directs attention and a label that replaces it. She never said that the bird was a dove and left it there. She said listen, and then when I had found the bird she made me wait until it called again so that the sound and the sight arrived together. A label that closes the question is a mistake. A label that tells you where to look is the only instrument you have."
  ].join("\n\n");

  var P9A_Q = [
    {
      id: 'vnc3-p1a',
      prompt: "The author's grandmother says 'you learn the sound and the sound tells you where to look' in order to",
      options: ["explain why her own hearing is better than the author's eyesight in a wood at dawn.", "argue that field guides are unreliable because they begin with the wrong advice.", "concede that distinguishing two similar birds is beyond most beginners.", "describe a method in which a category arrives first and then directs the search."],
      answer: 3,
      evidence: "the label arrives before the evidence and then directs the search",
      explanation: "Key Concept: The quoted instruction is a procedure, not a boast. It says the identification comes first and that the identification is useful because it tells the eye where to go.\nStep-by-Step Solution: The author immediately glosses the sentence two paragraphs later as a method in which \"the label arrives before the evidence and then directs the search\", which is exactly what option 4 restates. The passage never compares her hearing with his eyesight, so option 1 misreads the anecdote as a claim about senses. Field guides are treated sympathetically -- they are right about the danger of premature labels -- so option 2 inverts the passage. Option 3 contradicts the fact that the author does learn to do it.\nExam Trap: Option 1 is tempting because the scene is at dawn and hinges on hearing, but the passage is about a method of attention, and it explicitly refuses to make the grandmother's ear the point."
    },
    {
      id: 'vnc3-p1b',
      prompt: "Which of the following best describes the author's attitude to the advice he read in field guides?",
      options: ["He treats it as a caution written for amateurs that has no bearing on real practice.", "He comes to regard it as simply mistaken, having tested it against his own experience.", "He believes it is correct in principle but impossible to apply without a teacher.", "He accepts its warning about deciding too early but rejects it as a complete method."],
      answer: 3,
      evidence: "What she was careful about, and what the field guides are right about",
      explanation: "Key Concept: The author's position on the field guides is qualified rather than dismissive, and the qualification is announced in the first clause of the last paragraph.\nStep-by-Step Solution: Paragraph four opens by granting that the guides \"are right about\" the distinction between a label that directs and one that replaces, so the warning is accepted. But paragraph three argues that unaided observation cannot be sustained, so the warning cannot stand alone as a method. Together these give option 4. Option 1 is wrong because the guides are credited with being right about something. Option 2 is wrong because he never calls them mistaken. Option 3 is wrong because nothing in the passage says the principle cannot be applied; the author applies it.\nExam Trap: \"What she was careful about, and what the field guides are right about\" is easy to read as a contrast between her and the guides, but the conjunction \"and\" links them on the same side."
    },
    {
      id: 'vnc3-p1c',
      prompt: "The author says that without a category a person sees 'a green blur and then stops seeing it'. This is offered as evidence that",
      options: [
        "attention in a wood declines quickly unless a companion keeps pointing things out.",
        "the eye is a weaker instrument than the ear for distinguishing similar species.",
        "perception unsupported by a category cannot be sustained even briefly.",
        "beginners should be taught the calls of birds before they are taught to look."
      ],
      answer: 2,
      evidence: "the eye cannot hold what the mind has no slot for",
      explanation: "Key Concept: The sentence is doing work in an argument about method, and the claim it supports is the one immediately following it.\nStep-by-Step Solution: The passage's own gloss is that \"the eye cannot hold what the mind has no slot for\", which is a claim about the limits of uncategorised perception, and option 3 restates it. The sentence is not about the need for a companion, though the anecdote has one; it is not a comparison of eye and ear; and it does not recommend a teaching order, which is option 4's addition.\nExam Trap: Option 4 sounds like the grandmother's method and is therefore attractive, but the passage uses the blur to establish a limit on perception, not a syllabus."
    },
    {
      id: 'vnc3-p1d',
      prompt: "Which of the following, if true, would most weaken the author's argument in the third paragraph?",
      options: ["Some experienced birdwatchers identify species from a single call without ever seeing the bird.", "Children who grow up in cities recognise fewer bird species than children who grow up near woodland.", "Field guides include illustrations of plumage because calls vary between regions.", "Beginners shown photographs of common birds learn to spot them faster than beginners taught their calls."],
      answer: 3,
      evidence: "A person standing in a wood without a category does not see more",
      explanation: "Key Concept: The third paragraph claims that an uncategorised observer sees less, not more. To weaken it, an option must show uncategorised attention succeeding.\nStep-by-Step Solution: Option 4 reports that visual training without calls produces faster spotting, which is direct evidence against the claim that categories must arrive first. Option 1 concerns experts who already have categories, so it does not bear on beginners; if anything it fits the argument. Option 2 is consistent with the claim that categories help. Option 3 explains a publishing convention and says nothing about whether uncategorised looking is possible.\nExam Trap: Option 1 is the trap for a careless reader, because it mentions experts identifying without seeing -- but expert identification is the strongest case of a category arriving first, so it supports rather than weakens."
    },
    {
      id: 'vnc3-p1e',
      prompt: "The author's grandmother made him wait until the bird called again so that",
      options: ["he would learn how long a spotted dove's call interval typically lasts.", "she could be certain that he had correctly identified the species she named.", "he would stop relying on her judgment and begin to trust his own senses.", "the label and the perception would be joined rather than merely asserted."],
      answer: 3,
      evidence: "so that the sound and the sight arrived together",
      explanation: "Key Concept: The final paragraph distinguishes a label that closes a question from one that directs attention, and the waiting is the mechanism that keeps the label open.\nStep-by-Step Solution: The author states the purpose directly: she made him wait \"so that the sound and the sight arrived together\", which joins the two rather than substituting one for the other, and that is option 4. Nothing is said about call intervals, about testing him, or about weaning him from her judgment.\nExam Trap: Option 2 treats the episode as an examination, which fits the word \"made me\", but the purpose clause in the sentence supplies the actual reason and it is about joining, not verifying."
    },
    {
      id: 'vnc3-p1f',
      prompt: "Which statement best captures the passage's central claim?",
      options: [
        "Careful observation is the foundation of natural history and should be taught first.",
        "Expertise consists in replacing naive perception with inherited categories of things.",
        "A category is an instrument of attention, and its value depends on what is done with it.",
        "Labels are unavoidable in perception, and so disputes about method are groundless."
      ],
      answer: 2,
      evidence: "A label that tells you where to look is the only instrument you have.",
      explanation: "Key Concept: The passage argues for a middle position: categories are necessary, and they are either instruments or substitutes depending on use.\nStep-by-Step Solution: The final sentence calls a directing label \"the only instrument you have\", and the preceding sentence warns that a closing label is a mistake, so the claim is about the use of categories, which is option 3. Option 1 is the position the passage argues against. Option 2 ignores the warning and makes expertise pure replacement. Option 4 draws a conclusion about disputes being groundless, which the passage does not defend.\nExam Trap: Option 2 is the passage's own description of what happens without a category, stated as though it were the thesis; the thesis adds the qualification that the passage spends its last paragraph making."
    }
  ];

  /* =====================================================================
   * PAPER 09 — passage B: the queue behind the average
   * =================================================================== */

  var P9B = [
    "A city transport department announces that it has improved its bus network because the average wait across all routes has fallen from eleven minutes to nine. The figure is arithmetically correct and practically misleading, and the reason is worth stating precisely, since the same error appears in almost every public service that reports an average to its users.",
    "An average wait is a statement about the network. A passenger experiences a wait on one route, at one stop, at one time of day, and what governs her experience is not the mean of all waits but the shape of their distribution. A network can lower its mean while making the worst waits worse, and it very often does: the cheapest way to reduce an average is to add capacity where demand is already high, since that is where the most journeys are and therefore where a small change moves the total most. The routes that were infrequent stay infrequent, and the stops that were served twice an hour are still served twice an hour.",
    "This is not an argument against averages. A department that published nothing would be worse. It is an argument that the mean and the tail answer different questions, and that the passenger's question is a tail question. She does not ask how long the average journey waits. She asks how long she might wait, and the honest answer to that is a statement about the slowest tenth of waits, or about the longest gap in the timetable on the route she uses.",
    "There is a further difficulty, which is that the tail is not merely a number but a shape. Waits that cluster around a mean behave quite differently from waits that are usually short and occasionally enormous. A route with a bus every twelve minutes has a maximum wait of twelve minutes; a route with three buses in a morning and none in the afternoon has a mean that may be much lower and an afternoon that is unusable. Both routes can report the same average. Only one of them can be relied on, and the difference is invisible in the figure the department has chosen to publish."
  ].join("\n\n");

  var P9B_Q = [
    {
      id: 'vnc3-p2a',
      prompt: "The author calls the reduced average 'arithmetically correct and practically misleading' because",
      options: ["the department has calculated the mean over too few routes to be meaningful.", "an average can only be computed when the underlying waits are evenly distributed.", "passengers systematically overestimate how long they have been waiting for a bus.", "the mean answers a question about the network while the passenger asks one about her own wait."],
      answer: 3,
      evidence: "the mean and the tail answer different questions, and that the passenger's question is a tail question",
      explanation: "Key Concept: The distinction the whole passage rests on is between a statistic that describes a system and one that describes an individual's exposure.\nStep-by-Step Solution: The phrase is explained in paragraph two, where the author contrasts \"a statement about the network\" with \"a wait on one route, at one stop, at one time of day\", and paragraph three states it as the mean and the tail answering different questions. Option 4 is that distinction. Nothing is said about sample size, so option 1 invents a flaw. Option 2 is false as arithmetic and is not the passage's objection. Option 3 introduces a psychological claim the passage never makes.\nExam Trap: Option 2 borrows the passage's vocabulary of distribution and sounds like a technical objection, but the author explicitly says the figure is arithmetically correct, so the objection cannot be arithmetic."
    },
    {
      id: 'vnc3-p2b',
      prompt: "According to the passage, why does reducing an average most often leave infrequent routes unchanged?",
      options: [
        "Infrequent routes serve too few passengers to appear in the department's calculations.",
        "Improving an average is cheapest where the volume of journeys already makes it responsive.",
        "Transport departments lack the timetabling data needed to reschedule rural routes.",
        "Passengers on infrequent routes complain less often than passengers on busy ones."
      ],
      answer: 1,
      evidence: "the cheapest way to reduce an average is to add capacity where demand is already high",
      explanation: "Key Concept: The author supplies a mechanism, and the mechanism is about where a marginal change moves the total.\nStep-by-Step Solution: The passage says the cheapest way to reduce an average is to add capacity where demand is high, \"since that is where the most journeys are and therefore where a small change moves the total most\", and notes that low-frequency routes stay as they were. That is option 2. Sample coverage, data availability and complaint behaviour are all absent from the passage.\nExam Trap: Option 1 uses the word \"passengers\" and so feels connected to the paragraph's point about volume, but the passage's explanation is about arithmetic leverage on a total, not about anyone being overlooked in a survey."
    },
    {
      id: 'vnc3-p2c',
      prompt: "The contrast between the two routes in the last paragraph is intended to show that",
      options: ["routes with more buses in the morning are better managed than routes with fewer.", "the maximum wait is always a fairer measure than the mean wait on any route.", "a timetable with three buses a day cannot meaningfully report an average at all.", "identical averages can conceal differences in the reliability a passenger actually depends on."],
      answer: 3,
      evidence: "Both routes can report the same average. Only one of them can be relied on",
      explanation: "Key Concept: The example is constructed so that the two cases are indistinguishable by the published figure and distinguishable by experience.\nStep-by-Step Solution: The passage says both routes \"can report the same average\" while \"only one of them can be relied on\", which is precisely option 4. It makes no claim about management quality, so option 1 attributes an evaluation that is not there. Option 2 overstates: the passage prefers tail statements but does not say a maximum is always fairer. Option 3 denies that a mean can be computed, which is arithmetically false and not what the author argues.\nExam Trap: Option 2 is the trap for a reader who converts the passage's preference for tail measures into an absolute rule; the author calls the tail \"the honest answer\" for a passenger, not the universally correct statistic."
    },
    {
      id: 'vnc3-p2d',
      prompt: "Which of the following does the author admit about averages?",
      options: [
        "They are unnecessary when a department can publish a full timetable instead.",
        "They are the only figure that permits comparison between two different routes.",
        "Publishing something is better than publishing nothing, even if it is a mean.",
        "They become accurate once the tail of the distribution has been corrected."
      ],
      answer: 2,
      evidence: "A department that published nothing would be worse.",
      explanation: "Key Concept: The third paragraph opens with a concession, and concessions in argumentative prose are where a careless reader sees a contradiction.\nStep-by-Step Solution: The author writes that this \"is not an argument against averages\" and that a department that published nothing \"would be worse\", which is option 2's claim. Option 1 turns the concession into a dismissal. Option 2 (the mean as the only comparative figure) is never claimed. Option 4 misstates the relationship: the author wants a tail figure alongside the mean, not a repair that makes the mean accurate.\nExam Trap: The passage is largely critical of the average, so a reader may take the concession as politeness rather than as a claim; but it is load-bearing, because it is what keeps the argument from being an attack on measurement itself."
    },
    {
      id: 'vnc3-p2e',
      prompt: "The author's tone towards the transport department is best described as",
      options: [
        "contemptuous of its competence and sceptical of its motives for publishing.",
        "critical of its choice of statistic while allowing that publishing is worthwhile.",
        "sympathetic to its constraints and doubtful that any better figure exists.",
        "neutral, since the passage describes a general problem rather than a particular case."
      ],
      answer: 1,
      evidence: "A department that published nothing would be worse.",
      explanation: "Key Concept: Tone questions in this section are usually settled by a concessive clause, because the concession is where the author's qualification lives.\nStep-by-Step Solution: The author objects to the mean as the published figure but twice protects the department from the stronger charge -- averages are not the enemy, and silence would be worse. That is measured criticism, option 2. Nothing suggests contempt for competence or suspicion of motive, so option 1 overshoots. Option 3 understates: the author is confident a tail figure exists and recommends it. Option 4 ignores the explicit judgement in the concession.\nExam Trap: Option 4 is attractive because the passage generalises to \"almost every public service\", but a general argument can still carry a clear evaluative stance, and this one does."
    },
    {
      id: 'vnc3-p2f',
      prompt: "Which of the following would the author most likely recommend to the department?",
      options: [
        "Replace the average wait with the maximum wait on the network's slowest route.",
        "Report the longest scheduled gap on each route alongside the network average.",
        "Weight the average by the number of passengers using each route and republish.",
        "Publish the average wait separately for each route instead of for the network."
      ],
      answer: 1,
      evidence: "a statement about the slowest tenth of waits, or about the longest gap in the timetable on the route she uses",
      explanation: "Key Concept: The recommendation must follow the author's stated remedy rather than merely being more detailed than the current figure.\nStep-by-Step Solution: The passage names the honest answer as a statement about the slowest tenth of waits or \"the longest gap in the timetable on the route she uses\", which is option 2: a tail figure, per route, next to the mean. Option 1 replaces the mean entirely and takes a single network-wide extreme, which the author does not propose. Option 3 stays inside the mean and so repeats the error. Option 4 removes the network figure the author explicitly defends.\nExam Trap: Option 4 is attractive because it is more granular and the author does discuss routes, but per-route means are still means, and the passage's objection is to the statistic, not to its level of aggregation."
    }
  ];

  /* =====================================================================
   * PAPER 09 — the host-guest dialogue: who owns what was dug up
   * =================================================================== */

  var P9D = [
    "Host: You have spent a decade arguing that museums should return objects they acquired during the colonial period, and you have been accused of wanting to empty the great collections. Is that fair?",
    "Guest: It is fair as a description of my conclusions and wrong as a description of my reasoning, and the gap between those two is where most of this argument actually lives. I do not begin from a principle that objects belong where they were made. I begin from a narrower factual claim, which is that a great many of the acquisitions were not purchases in any sense a court would recognise today. When a British officer in 1897 removed bronzes from a palace he had just shelled, the transaction record says he acquired them. Nobody consented. The question I am interested in is what a collection is, once you know that.",
    "Host: But plenty of the objects were bought. Traders sold things, and the sellers were not always coerced.",
    "Guest: Some were certainly bought, and I have never argued otherwise. What I would say is that the honest form of the buyers' argument is not \"we own it because we paid\" but \"this has been here a long time and people now study it here\". Those are different claims, and the second one is much stronger, which is why so few institutions make it plainly. It concedes that the original title is weak and rests on present value instead.",
    "Host: Suppose I accept that. Does the second claim get you anywhere? A museum in London can show a bronze to two million people a year. The museum in the country it came from may show it to twenty thousand.",
    "Guest: That is the real argument against me, and I want to be careful not to answer a version of it that is easier. Audience numbers are not nothing. But the figure I would set beside them is not the number who see the object; it is the number who can study it as evidence about their own past, and that number is not obviously maximised by putting everything in the largest room. There is also a question about what the object is for. A bronze that is displayed as an example of technique is doing something different from a bronze that is displayed as a record of what happened to the place it came from.",
    "Host: So the answer is somewhere in between.",
    "Guest: The answer is that \"in between\" describes the outcome and not the test. If I am asked whether a particular piece should go back, I do not want to consult a figure about the balance of benefits. I want to ask a question about how it left, and whether the institution that holds it will say so in its own label. That last part is not a small thing. A collection that describes an object as acquired in 1897, by whom, and under what circumstances, is making a different claim on the object than one that describes it as part of a bequest."
  ].join("\n\n");

  var P9D_Q = [
    {
      id: 'vnc3-d1',
      prompt: "The guest says that the accusation against her conclusions is 'fair' but the description of her reasoning is 'wrong' in order to",
      options: ["admit that she has been unable to persuade most museum directors of her case.", "separate her academic writing from her public campaigning on restitution.", "signal that she accepts the charge of wanting to empty the great collections.", "concede the practical effect of her position while relocating the dispute to its grounds."],
      answer: 3,
      evidence: "the gap between those two is where most of this argument actually lives",
      explanation: "Key Concept: The distinction between a conclusion and the route to it is the guest's opening move, and she says explicitly that the argument lives in the gap.\nStep-by-Step Solution: She grants that her conclusions would empty some collections and denies that her reasoning starts from an abstract principle of belonging, then supplies the narrower factual premise she does start from. That is option 4: effect conceded, grounds relocated. She gives no evidence about persuasion, nothing about her own writing versus campaigning, and she does not accept the charge itself.\nExam Trap: Option 3 is the trap because \"it is fair\" sounds like agreement, but the fairness is limited to a description of her conclusions, and the sentence immediately contrasts it with what is wrong."
    },
    {
      id: 'vnc3-d2',
      prompt: "Why does the guest describe the 1897 removal in such specific detail?",
      options: [
        "To show that the law of the period would also have regarded the removal as illegitimate.",
        "To supply a concrete case in which the record says acquired and the fact is consent absent.",
        "To establish that violence was used in the majority of colonial acquisitions.",
        "To demonstrate that she is not relying on a general principle about where objects belong."
      ],
      answer: 1,
      evidence: "the transaction record says he acquired them. Nobody consented",
      explanation: "Key Concept: The example is doing the work of her narrow factual premise, and the premise is about the relation between a record and a fact.\nStep-by-Step Solution: She introduces the case as evidence for the claim that many acquisitions \"were not purchases in any sense a court would recognise today\", and the detail dramatises the gap between what the record says and what happened. Option 2 states that exactly. She does not cite the law of the period, does not generalise a share of cases, and the example is offered as a case rather than as a repudiation of principle.\nExam Trap: Option 4 is attractive because she has just denied beginning from a principle, but the example does not prove that denial; it carries her positive premise, which is about records and consent."
    },
    {
      id: 'vnc3-d3',
      prompt: "When the host says 'plenty of the objects were bought', the guest's reply treats this as",
      options: [
        "an irrelevant objection, since she has already restricted her claim to seized objects.",
        "a correction she accepts, which requires her to abandon the narrower factual premise.",
        "a weaker version of the institutions' case than the one they could properly make.",
        "proof that the acquisition record cannot be used to settle questions of title."
      ],
      answer: 2,
      evidence: "the honest form of the buyers' argument is not \"we own it because we paid\"",
      explanation: "Key Concept: The guest does not dispute the fact; she argues that the fact is a poor foundation and identifies a better one that the institutions avoid stating.\nStep-by-Step Solution: She concedes that some were bought, then says the honest form of the buyers' case is not \"we own it because we paid\" but a claim about present use, and that the second is stronger and less often made. That is option 3. She never restricts her claim to seized objects only, so option 1 is wrong; she does not abandon the premise, so option 2 is wrong; and option 4 overstates a point about argument into a point about evidence being unusable.\nExam Trap: Option 1 fits the word \"narrower\" she used earlier and so feels consistent, but she says explicitly that she has never argued otherwise, which means the objection is absorbed rather than excluded."
    },
    {
      id: 'vnc3-d4',
      prompt: "The guest's response to the audience-numbers argument shows that she",
      options: [
        "regards visitor figures as irrelevant to any decision about where an object should be held.",
        "accepts the argument's premise but denies that visitor numbers measure the relevant benefit.",
        "believes that the largest collections are worse at scholarship than smaller institutions.",
        "thinks the host has raised a version of the objection that she need not answer."
      ],
      answer: 1,
      evidence: "Audience numbers are not nothing. But the figure I would set beside them",
      explanation: "Key Concept: She begins by refusing the easy route -- she says she will not answer an easier version of the objection -- and then grants the premise while contesting the measure.\nStep-by-Step Solution: \"Audience numbers are not nothing\" concedes the premise; the sentence that follows substitutes a different count, of those who can study the object as evidence about their own past. That is option 2. Option 1 is too strong because she grants the numbers are not nothing. Option 3 is not claimed. Option 4 is the opposite of what she says, since she expressly declines the easier version.\nExam Trap: Option 4 is tempting because she does distinguish a real argument from an easier one, but the easier version is one she refuses to answer, not the one the host actually put."
    },
    {
      id: 'vnc3-d5',
      prompt: "What does the guest's final answer suggest about how she would decide a particular case?",
      options: [
        "She would weigh the educational benefit to the holding institution against the claim of origin.",
        "She would ask how the object left and whether the holder describes that honestly.",
        "She would refer the question to an international body rather than decide it herself.",
        "She would return any object whose acquisition was not a genuine purchase."
      ],
      answer: 1,
      evidence: "I want to ask a question about how it left, and whether the institution that holds it will say so in its own label",
      explanation: "Key Concept: The last turn explicitly separates the outcome from the test, and the test she names is procedural rather than a balance of benefits.\nStep-by-Step Solution: She says directly that she does not want to consult a figure about the balance of benefits and wants instead to ask how the object left and whether the institution will say so in its label, which is option 2. Option 1 is the approach she rejects. No adjudicating body is mentioned. Option 4 is a rule about purchases, which she has just said is not her test.\nExam Trap: Option 1 is the intuitive reading of \"somewhere in between\", which the host offers and she accepts as a description of outcomes; her point is that describing the outcome does not supply the method."
    },
    {
      id: 'vnc3-d6',
      prompt: "The guest's remark that honest labelling 'is not a small thing' implies that",
      options: ["institutions would return more objects if the administrative cost were lower.", "scholars should not rely on museum labels when they are writing about provenance.", "the manner of acquisition matters less than how the object is currently displayed.", "the wording of a museum label can itself be a claim about entitlement to the object."],
      answer: 3,
      evidence: "A collection that describes an object as acquired in 1897, by whom, and under what circumstances, is making a different claim on the object",
      explanation: "Key Concept: The label is presented as an assertion of title, which is why describing the acquisition honestly changes the institution's position.\nStep-by-Step Solution: She contrasts a label that states the circumstances of acquisition with one that calls the object part of a bequest, and says the first is \"making a different claim on the object\". That is option 4. Nothing is said about administrative cost, about scholars' reliance on labels, or about display mattering more than acquisition.\nExam Trap: Option 3 reverses her emphasis: the whole passage treats how an object left as the central question, and the label matters precisely because it records that."
    }
  ];

  /* =====================================================================
   * PAPER 09 — the standalone block: completion, correction, vocabulary
   * =================================================================== */

  var P9_C = [
    {
      id: 'vnc3-c01',
      topic: 'Paragraph Completion',
      prompt: "A firm that measures its engineers on the number of defects they close will get fewer open defects and will not get better software. Closing a defect is cheap; preventing one is expensive and invisible. Within a year the defect count falls and the product does not improve, because the measure has taught everyone to work on the cheapest part of the problem. ______",
      options: [
        "Engineers should therefore be measured on the quality of the code they write.",
        "Defect counts are a poor measure and should be abandoned altogether.",
        "The failure is not in the metric's arithmetic but in what it rewards people for doing.",
        "Most software firms have historically underinvested in testing and quality assurance."
      ],
      answer: 2,
      explanation: "Key Concept: The paragraph has built a mechanism -- a measure that is accurate and still harmful -- so the closing sentence must name where the failure lies, not propose a replacement.\nStep-by-Step Solution: The paragraph insists the count really does fall, which rules out the idea that the number is wrong. What is wrong is the behaviour it selects. Option 3 says exactly that: the arithmetic is fine, the incentive is not. Options 1 and 2 both jump to a prescription without having identified the defect, and option 4 substitutes a historical generalisation for the paragraph's argument.\nExam Trap: Option 2 is the tempting one because the paragraph is critical of the metric, but the paragraph's point is that the metric is not inaccurate -- it is accurate and misdirecting, which is a different diagnosis."
    },
    {
      id: 'vnc3-c02',
      topic: 'Paragraph Completion',
      prompt: "The earliest printed maps of a coastline are often more accurate in their outlines than maps drawn a century later. The reason is not that cartography declined. It is that the later maps were drawn to be used at sea, and a chart optimised for a navigator simplifies the shore deliberately, because a navigator needs the shape of the water and not the shape of the land. ______",
      options: ["The earlier maps should be regarded as superior examples of the cartographer's craft.", "Navigators were consulted far more often than landsmen when the charts were prepared.", "Accuracy is therefore a property a map possesses only relative to the use it is put to.", "Coastal outlines are among the most difficult features for any mapmaker to record."],
      answer: 2,
      explanation: "Key Concept: The paragraph has set up a paradox -- later maps are worse in outline -- and then dissolved it by showing the two maps serve different purposes.\nStep-by-Step Solution: Once the simplification is deliberate and useful, the word accuracy stops meaning a single scale, so option 3 is the conclusion the argument earns. Option 1 reinstates the paradox the paragraph has just resolved. Option 2 is a claim about consultation that the paragraph does not make. Option 4 is a general observation that explains nothing about the contrast.\nExam Trap: Option 1 reads like a fair summary of the first sentence, but the paragraph's whole movement is away from ranking the two maps and towards distinguishing their tasks."
    },
    {
      id: 'vnc3-c03',
      topic: 'Paragraph Completion',
      prompt: "When a hospital introduces a computer system for ordering blood tests, the number of tests ordered usually rises sharply for several months. Clinicians are not ordering tests they believe to be unnecessary; they are ordering tests they would previously have decided against because ordering them was inconvenient. The system has not changed anyone's judgement. ______",
      options: [
        "It has removed a cost that was quietly doing the work of a clinical guideline.",
        "It follows that computerised ordering systems increase the cost of hospital care.",
        "Clinicians should be required to justify each test in writing before ordering it.",
        "The rise is temporary and the number of tests returns to its earlier level."
      ],
      answer: 0,
      explanation: "Key Concept: The paragraph identifies a friction that was functioning as a constraint, and the concluding sentence should name that function.\nStep-by-Step Solution: If judgement is unchanged and ordering rises, the inconvenience was suppressing orders all along, which is what option 1 says. Option 2 converts a specific mechanism into a general cost claim the paragraph has not established. Option 3 proposes a policy in place of a conclusion. Option 4 predicts a return to baseline, which contradicts the paragraph's claim that no one's judgement changed.\nExam Trap: Option 4 is attractive because it sounds like a cautious, empirical ending, but it cannot be reconciled with the sentence immediately before it: if the inconvenience alone was the barrier, removing it does not un-remove itself."
    },
    {
      id: 'vnc3-c04',
      topic: 'Paragraph Completion',
      prompt: "A photograph of a crowd is evidence that a crowd was there, and it is not evidence of how large the crowd was. The frame decides what counts, and a photographer who fills the frame with people has made a choice about the edges. Every count taken from such a photograph inherits that choice, and inherits it silently, because the edge of a photograph looks like the edge of the world rather than like a decision. ______",
      options: [
        "Photographs are therefore of limited value in reporting on public gatherings.",
        "The number a picture yields is a number about the picture before it is one about the crowd.",
        "Photographers should be required to record the extent of the ground they cover.",
        "Crowd estimates made from the air are more reliable than those made at ground level."
      ],
      answer: 1,
      explanation: "Key Concept: The paragraph's argument is that a figure derived from a framed image carries the frame's assumptions, so the conclusion concerns what the number is a number about.\nStep-by-Step Solution: The paragraph moves from \"the frame decides what counts\" to \"every count inherits that choice\", and option 2 completes that thought without overreaching. Option 1 draws a general dismissal of photographs that the first sentence explicitly contradicts. Option 3 proposes a remedy the paragraph has not argued for. Option 4 introduces a comparison with aerial photography that appears nowhere.\nExam Trap: Option 1 sounds like the practical upshot of a paragraph about limitations, but the passage opens by granting photographs real evidentiary value, so a wholesale dismissal overshoots."
    },
    {
      id: 'vnc3-c05',
      topic: 'Paragraph Completion',
      prompt: "In most universities the examination timetable is fixed months before anyone knows which courses will be oversubscribed. Students then choose courses knowing the timetable and not knowing the demand, and the congestion that follows is treated as a problem of student choice. It is more accurately a problem of sequence: the constraint is announced before the information that would let anyone respond to it. ______",
      options: [
        "Students should be allowed to change courses after the first week of teaching.",
        "Oversubscribed courses should be expanded until demand no longer exceeds places.",
        "The timetable is not the cause of the congestion but the order of decisions is.",
        "Examination scheduling is a technical problem that most universities handle poorly."
      ],
      answer: 2,
      explanation: "Key Concept: The paragraph relocates a diagnosis -- from a failing of students to a failing of the order in which two decisions are made.\nStep-by-Step Solution: The author has just said the constraint arrives before the information, and option 3 completes that by naming the sequence rather than the timetable as the cause. Options 1 and 2 are remedies, and the paragraph is still diagnosing. Option 4 retreats to a vague complaint about competence that the paragraph's precise mechanism would not support.\nExam Trap: Options 1 and 2 are both plausible policies, which is exactly why they are wrong here: the paragraph has not finished establishing what the fault is, and a remedy chosen before the diagnosis is the error the paragraph is describing."
    },
    {
      id: 'vnc3-c06',
      topic: 'Paragraph Completion',
      prompt: "A dictionary entry records that a word was used in a particular way, not that it ought to be. This is obvious in principle and forgotten in argument, usually at the moment someone wants to settle a dispute about usage. The entry is then produced as though it were a ruling. But a lexicographer who declined to record a widespread usage would be producing a worse dictionary, not a stricter one. ______",
      options: [
        "Dictionaries should therefore be revised more frequently than they currently are.",
        "Descriptive and prescriptive accounts of language cannot both be correct.",
        "The authority a dictionary carries is a habit of its readers, not a claim it makes.",
        "Most disputes about usage are settled by appeal to the earliest recorded instance."
      ],
      answer: 2,
      explanation: "Key Concept: The paragraph separates what a dictionary does from the authority readers invest in it, and the conclusion should name that separation.\nStep-by-Step Solution: Having shown that a good dictionary must record usage it does not endorse, the paragraph's next step is to say that the ruling was never the dictionary's to issue, which is option 3. Option 1 is a practical suggestion with no basis in the argument. Option 2 sets up a conflict the paragraph has just dissolved. Option 4 introduces etymology, which the paragraph does not discuss.\nExam Trap: Option 2 is tempting because the paragraph uses both \"records\" and \"ought\", but the whole point is that these are not rivals -- the dictionary only ever did the first, and readers supply the second."
    },
    {
      id: 'vnc3-c07',
      topic: 'Paragraph Completion',
      prompt: "A charity that reports the proportion of donations spent on administration is reporting a ratio it can control and a question it did not ask. The ratio is cheap to lower: move a cost into programme spending, or run the organisation with fewer people than the work requires. Neither change makes the charity better at what it exists to do, and the second may make it worse. ______",
      options: [
        "Donors should give to charities that publish fully audited accounts.",
        "The measure rewards the appearance of efficiency at the expense of the capacity to deliver.",
        "Administrative costs in the charitable sector are lower than commonly supposed.",
        "Charities should be permitted to exclude fundraising costs from the ratio."
      ],
      answer: 1,
      explanation: "Key Concept: The paragraph shows a metric that can be improved without improving the thing it is supposed to measure, which is the same structure as the earlier defect example.\nStep-by-Step Solution: Both routes to a lower ratio are shown to leave the charity no better or worse off in mission terms, so the conclusion names what the measure actually rewards, which is option 2. Options 1 and 4 are prescriptions the paragraph has not earned. Option 3 is a factual aside about levels rather than about the measure's logic.\nExam Trap: Option 4 looks like a technical refinement of the same measure, but the paragraph's objection is not that the ratio is defined too broadly; it is that the ratio can fall while the charity weakens."
    },
    {
      id: 'vnc3-c08',
      topic: 'Paragraph Completion',
      prompt: "Weather forecasting improved enormously once forecasters stopped being scored on whether it rained and started being scored on the probability they had assigned to rain. A forecaster who says eighty per cent and is right four times in five is doing well. A forecaster who says it will rain and is right four times in five is doing something the first one cannot be compared with. ______",
      options: [
        "Scoring forecasters on outcomes was therefore a mistake from the beginning.",
        "The change made it possible to be wrong and still be judged accurate.",
        "A measure has to match the form of the claim being made before it can rank anyone.",
        "Probabilistic forecasts are more useful to the public than categorical forecasts."
      ],
      answer: 2,
      explanation: "Key Concept: The example contrasts two kinds of claim, and the conclusion should be about the fit between a claim and its measure.\nStep-by-Step Solution: A probability and a prediction are different objects, so scoring one with the other's rule is not comparing like with like, which option 3 states. Option 1 overstates a chronological story into a verdict. Option 2 mistakes calibration for excuse -- being wrong four times in five at eighty per cent is not being judged accurate. Option 4 is a claim about public usefulness, not about measurement.\nExam Trap: Option 2 sounds like a sharp observation about probabilistic scoring, but it misdescribes the arithmetic: a forecaster at eighty per cent who is right four times in five is being held to a standard, not let off one."
    },
    {
      id: 'vnc3-c09',
      topic: 'Paragraph Completion',
      prompt: "A trial that finds no difference between two treatments is often reported as showing that the treatments are equivalent. It has shown nothing of the kind. It has shown that this trial, with this many patients, could not distinguish them. A small trial is a weak instrument, and a weak instrument returning a null reading is evidence about the instrument. ______",
      options: [
        "Small trials should therefore not be attempted in the first place.",
        "Absence of a detected difference is not the same finding as absence of a difference.",
        "Equivalent treatments are rare and are usually identified by very large trials.",
        "Statistical significance is a less useful concept than clinical significance."
      ],
      answer: 1,
      explanation: "Key Concept: The paragraph trades on the distinction between failing to detect something and establishing its absence, and the conclusion should state it.\nStep-by-Step Solution: The last line says a null reading from a weak instrument is evidence about the instrument, and option 2 gives that as a general principle. Option 1 forbids small trials, which the paragraph does not do. Option 3 asserts a rarity claim the paragraph never makes. Option 4 raises a different statistical controversy.\nExam Trap: Option 3 is attractive because it mentions large trials, which the paragraph's logic would endorse, but the paragraph is correcting an interpretation of a null result, not estimating how common equivalence is."
    },
    {
      id: 'vnc3-c10',
      topic: 'Paragraph Completion',
      prompt: "Public libraries report loans, and loans have fallen for two decades. The fall is real and it is also a record of what the library did, not of what people did with it. A reader who consults a reference work in the building, or who uses the reading room for four hours, contributes nothing to the loan count. A library judged by loans is being judged on the smallest part of its work. ______",
      options: [
        "Libraries should introduce measures that count consultation and time spent on the premises.",
        "The decline in loans is a consequence of the growth of online information sources.",
        "Lending is the traditional function of a public library and should be protected.",
        "A fall in a number can mean that the thing counted has narrowed, not that the activity has."
      ],
      answer: 3,
      explanation: "Key Concept: The paragraph's conclusion is a general point about what a falling count can mean, illustrated by the library.\nStep-by-Step Solution: The argument shows that the activity persists while the counted part of it shrinks, so option 4 is the generalisation the paragraph has built. Option 1 is a specific recommendation and a narrower claim than the paragraph's. Option 2 offers a cause for the decline that the paragraph never discusses. Option 3 abandons the argument for a defence of tradition.\nExam Trap: Option 1 is the most tempting because it follows from the complaint, but the paragraph's final sentence is a judgement about the adequacy of a measure, and its logic supports a claim about counting in general rather than one remedy in one institution."
    },
    {
      id: 'vnc3-c11',
      topic: 'Paragraph Completion',
      prompt: "An organisation that publishes a target will hit the target. This is close to a law of institutional life, and it is not because the people in the organisation are dishonest. It is because a published target tells everyone what will be attended to, and everything else becomes the context in which the target is pursued. The target does not distort the work from outside; it becomes the definition of the work. ______",
      options: [
        "Targets should therefore be set by people outside the organisation being measured.",
        "The distortion is a design fault in measurement rather than a failure of character.",
        "Organisations that publish no targets perform better than those that publish several.",
        "Employees resent targets that they had no part in setting and quietly resist them."
      ],
      answer: 1,
      explanation: "Key Concept: The paragraph explicitly removes a moral explanation and replaces it with a structural one, so the conclusion must preserve that.\nStep-by-Step Solution: \"It is not because the people are dishonest\" rules out the character reading, and option 2 states the structural reading the paragraph has been building. Option 1 is a reform, not a conclusion. Option 3 compares target-free organisations, which the paragraph does not study. Option 4 reintroduces resistance and resentment, which is the failure-of-character story the paragraph rejects.\nExam Trap: Option 4 is a familiar claim about targets and fits the general topic, but it contradicts the paragraph's own premise, which is that nobody needs to be resentful for the distortion to occur."
    }
  ];

  var P9_S = [
    {
      id: 'vnc3-s01',
      topic: 'Error correction',
      prompt: "Neither the auditor nor the finance director were willing to sign the accounts until the missing invoices had been found.",
      options: [
        "was willing to sign",
        "were signing willingly",
        "have been willing to sign",
        "had been willing for signing"
      ],
      answer: 0,
      explanation: "Key Concept: With \"neither ... nor\", the verb agrees with the nearer subject, which here is singular.\nStep-by-Step Solution: \"The finance director\" is the subject closest to the verb, so the verb takes the singular form \"was\". The plural \"were\" is the common error because the sentence contains two people, but agreement follows the nearer noun. \"Were signing willingly\" keeps the plural and adds a progressive that the sentence's meaning does not ask for; \"have been willing\" is both plural and wrongly tensed against the past \"until\" clause; \"willing for signing\" is not an English construction.\nExam Trap: \"Were\" is chosen by candidates who hear the plural \"auditor and director\" and apply it to the verb, which is the one thing neither/nor forbids."
    },
    {
      id: 'vnc3-s02',
      topic: 'Error correction',
      prompt: "The report, together with its appendices, have been circulated to every member of the committee.",
      options: [
        "has been circulated",
        "have circulated",
        "are being circulated",
        "were circulated"
      ],
      answer: 0,
      explanation: "Key Concept: A phrase introduced by \"together with\" is parenthetical and does not change the number of the subject.\nStep-by-Step Solution: The subject is \"the report\", singular, so the verb is \"has been circulated\". The intervening phrase is set off by commas precisely to show that it is not part of the subject. \"Have circulated\" is plural and also drops the passive; \"are being circulated\" is plural; \"were circulated\" is plural and shifts the tense.\nExam Trap: The plural \"appendices\" sits immediately before the verb and pulls the ear towards a plural verb, which is the effect the parenthetical commas exist to prevent."
    },
    {
      id: 'vnc3-s03',
      topic: 'Error correction',
      prompt: "Hardly had the meeting begun when the chairman announced that the proposal was being withdrawn.",
      options: [
        "had the meeting begun when",
        "the meeting had begun than",
        "had the meeting began when",
        "did the meeting begin than"
      ],
      answer: 0,
      explanation: "Key Concept: \"Hardly\" in this inverted construction pairs with \"when\", and the auxiliary precedes the subject.\nStep-by-Step Solution: The sentence as printed is already correct, so the option that reproduces it is the answer. \"Hardly ... than\" is the wrong pairing; \"than\" belongs with \"no sooner\". \"Had the meeting began\" uses the past simple where the past participle is required after \"had\". \"Did the meeting begin than\" combines a wrong auxiliary with the wrong conjunction.\nExam Trap: Candidates who know the \"no sooner ... than\" pattern often correct this sentence into \"than\", which is the one change that breaks it. Hardly pairs with when; no sooner pairs with than."
    },
    {
      id: 'vnc3-s04',
      topic: 'Error correction',
      prompt: "The committee decided to postpone the decision, that was widely criticised by the staff association.",
      options: [
        "which was widely criticised",
        "that was criticised widely",
        "what was widely criticised",
        "which it was widely criticised"
      ],
      answer: 0,
      explanation: "Key Concept: A non-restrictive clause, marked off by a comma, takes \"which\" rather than \"that\".\nStep-by-Step Solution: The clause after the comma comments on the whole decision rather than identifying it, so it is non-restrictive and requires \"which\". Option 2 keeps \"that\" after a comma, which is the error being corrected. \"What\" cannot serve as a relative pronoun with an antecedent already present. \"Which it was\" inserts a pronoun that has no function and leaves the clause ungrammatical.\nExam Trap: \"That was criticised widely\" looks like a correction because it moves an adverb, but it leaves the original fault untouched and adds an awkwardness of its own."
    },
    {
      id: 'vnc3-s05',
      topic: 'Error correction',
      prompt: "Having been warned about the traffic, the delay was still considerable when the delegation arrived.",
      options: [
        "the delegation still faced a considerable delay",
        "the delay was considerable still",
        "it was still a considerable delay",
        "there was still a considerable delay"
      ],
      answer: 0,
      explanation: "Key Concept: A participial phrase at the start of a sentence must describe the subject of the main clause.\nStep-by-Step Solution: The people who were warned are the delegation, so the delegation must be the subject that follows. Option 1 supplies it. In options 2, 3 and 4 the subject is \"the delay\" or an expletive, which cannot have been warned, so the participle dangles.\nExam Trap: All three wrong options read smoothly, which is why the sentence survives in drafts; the fault is grammatical rather than audible, and only asking who was warned exposes it."
    }
  ];

  var P9_V = [
    {
      id: 'vnc3-v01',
      topic: 'Vocabulary in context',
      prompt: "The committee's report was ______: it listed every concern that had been raised and committed itself to none of them.",
      options: [
        "trenchant",
        "exhaustive",
        "circumspect",
        "equivocal"
      ],
      answer: 3,
      explanation: "Key Concept: The clause after the colon defines the word required -- a document that names everything and decides nothing.\nStep-by-Step Solution: \"Equivocal\" means open to more than one reading, deliberately non-committal, which is what listing concerns without adopting any produces. \"Trenchant\" means vigorous and incisive, the opposite of what such a report does. \"Exhaustive\" is tempting because the report does cover everything, but exhaustiveness is about coverage rather than commitment. \"Circumspect\" means cautious, which describes the author's manner rather than the document's refusal to decide.\nExam Trap: \"Exhaustive\" fits the first half of the sentence perfectly and the second half not at all; the colon makes the second half the definition."
    },
    {
      id: 'vnc3-v02',
      topic: 'Vocabulary in context',
      prompt: "For a decade the two economists were regarded as ______, publishing jointly so often that readers assumed a single mind behind both names.",
      options: [
        "collaborators",
        "acolytes",
        "antagonists",
        "anomalies"
      ],
      answer: 0,
      explanation: "Key Concept: The evidence clause supplies the meaning directly -- joint publication so frequent that readers conflated the two authors.\nStep-by-Step Solution: \"Collaborators\" names people who work together, which is exactly what the clause describes. \"Acolytes\" are followers of a teacher, which implies a hierarchy the sentence does not describe. \"Antagonists\" are opponents and contradicts the joint publication. \"Anomalies\" means irregularities, which nothing in the sentence supports.\nExam Trap: \"Acolytes\" is the trap for readers who take the phrase \"a single mind\" to imply one author leading another, but the sentence says the two names produced a single impression on readers, not that one dominated."
    },
    {
      id: 'vnc3-v03',
      topic: 'Vocabulary in context',
      prompt: "The biographer is ______ about her subject's finances, noting that the records are incomplete before drawing any conclusion from them.",
      options: [
        "censorious",
        "perfunctory",
        "scrupulous",
        "dismissive"
      ],
      answer: 2,
      explanation: "Key Concept: The participial phrase describes a method -- state the limits of the evidence, then reason -- and the blank must name the quality behind it.\nStep-by-Step Solution: \"Scrupulous\" means careful about doing what is right, and flagging incomplete records before using them is precisely that care. \"Censorious\" means severely critical, which describes a judgement of others rather than a handling of evidence. \"Perfunctory\" means done as a routine without care, which is the opposite of what the sentence describes. \"Dismissive\" would mean refusing the records, and she uses them.\nExam Trap: \"Perfunctory\" catches readers who read \"noting\" as a throwaway gesture, but the sentence's point is that the note is a deliberate qualification made before any conclusion."
    },
    {
      id: 'vnc3-v04',
      topic: 'Vocabulary in context',
      prompt: "The minister's assurance that the figures were provisional was ______: the same figures had been published as final in three successive annual reports.",
      options: [
        "disingenuous",
        "premature",
        "meticulous",
        "inadvertent"
      ],
      answer: 0,
      explanation: "Key Concept: The clause after the colon tells you that the assurance is false, and the blank has to name a falsity that is not accidental.\nStep-by-Step Solution: \"Disingenuous\" means pretending to be unaware of something one knows, which fits a minister calling figures provisional after publishing them as final three times. \"Premature\" would mean too early, which is nearly the opposite of the charge. \"Meticulous\" is a compliment. \"Inadvertent\" means accidental, which the three prior publications rule out.\nExam Trap: \"Premature\" shares the vocabulary of timing with \"provisional\" and so feels adjacent, but the evidence establishes repetition rather than haste."
    },
    {
      id: 'vnc3-v05',
      topic: 'Vocabulary in context',
      prompt: "The chair ran the meeting with an ______ manner that left no doubt who had decided what, and no one troubled to ask for a vote.",
      options: [
        "imperious",
        "indecisive",
        "affable",
        "impartial"
      ],
      answer: 0,
      explanation: "Key Concept: The relative clause and the second clause both describe an absence of any real deliberation.\nStep-by-Step Solution: \"Imperious\" means domineering, which matches a chair who leaves no doubt who decided and whose meeting needs no vote. \"Indecisive\" is contradicted by the certainty the sentence describes. \"Affable\" describes friendliness, which the sentence does not mention. \"Impartial\" contradicts the sentence, since the chair's own preferences are evidently decisive.\nExam Trap: \"Impartial\" is the word candidates expect in a sentence about chairing a meeting, but the sentence reports the opposite: a chair whose preferences settled every question."
    },
    {
      id: 'vnc3-v06',
      topic: 'Vocabulary in context',
      prompt: "The first year of the programme was ______, producing two findings that between them required the rest of the budget to investigate.",
      options: [
        "fruitful",
        "fruitless",
        "protracted",
        "perfunctory"
      ],
      answer: 0,
      explanation: "Key Concept: The participial clause reports a result -- two findings that generated a great deal of further work -- and the blank must name the result as productive.\nStep-by-Step Solution: \"Fruitful\" means producing useful results, which two findings that consumed the remaining budget plainly were. \"Fruitless\" says the opposite. \"Protracted\" means drawn out, a comment on duration rather than output. \"Perfunctory\" means done routinely without care, which the sentence does not suggest.\nExam Trap: \"Fruitless\" is chosen by readers who take the budget being consumed as a negative, but the sentence attributes the spending to the findings being worth pursuing."
    }
  ];

  var P9_J = [
    {
      id: 'vnc3-j1',
      topic: 'Para-jumbles',
      prompt: "1. The consequence for a reader is not that the account is false but that it cannot be checked, since the thing it describes no longer exists to be checked against.\n2. A witness who is interviewed years after an event does not retrieve a memory so much as reconstruct a scene with the vocabulary available at the time of the interview.\n3. This is why a careful investigator records the first account in the witness's own words, awkward phrasing and all, rather than tidying it into the language of the eventual report.\n4. Every retelling fixes some details more firmly and lets others go, and the account that emerges is shaped by what the listener asks about.",
      options: [],
      answerText: "2413",
      traps: [
        "2143",
        "2431",
        "1243"
      ],
      explanation: "Key Concept: Sentence 2 introduces the claim, sentence 4 develops it with a mechanism, sentence 1 states a consequence, and sentence 3 draws the procedural moral.\nStep-by-Step Solution: The opening must name the phenomenon, which only 2 does with its subject \"a witness who is interviewed years after an event\". Sentence 4 follows because \"every retelling\" continues the account of reconstruction. Sentence 1 then states what this costs the reader, and its \"the consequence\" needs a preceding account of a process. Sentence 3 closes with \"This is why\", which requires a conclusion or a consequence immediately before it -- and sentence 1 is that consequence.\nExam Trap: Putting 3 last looks right, and it is right, but many candidates reach it by placing 1 first because it reads like a topic sentence; \"the consequence\" is a backward reference and cannot open the passage."
    },
    {
      id: 'vnc3-j2',
      topic: 'Para-jumbles',
      prompt: "1. A street with no trees is measurably hotter than one with them, and the difference is largest at the hours when people are outdoors.\n2. Shade is therefore not a decoration added to a street but a piece of infrastructure that a street either has or lacks.\n3. City planting budgets, however, are usually held by parks departments and justified in terms of amenity rather than temperature.\n4. The result is that the tree is funded as something pleasant and audited as something optional, which is a fair description of how it is then maintained.",
      options: [],
      answerText: "2143",
      traps: [
        "1243",
        "2413",
        "2134"
      ],
      explanation: "Key Concept: The passage moves from a measurement to a reframing, then to a funding fact, then to the consequence of that fact.\nStep-by-Step Solution: Sentence 2 uses \"therefore\" and depends on a measurement before it, so 1 precedes 2. \"Shade is therefore not a decoration\" is the reframing that sets up the contrast with budget practice, so 3 follows naturally with \"however\". Sentence 4's \"The result is\" then closes by naming what that funding arrangement produces.\nExam Trap: The word \"therefore\" in sentence 2 makes it look like a conclusion for the end of the passage, but it concludes the measurement rather than the argument, and the passage needs sentence 3's \"however\" to turn."
    },
    {
      id: 'vnc3-j3',
      topic: 'Para-jumbles',
      prompt: "1. An archive that is complete is also an archive nobody has needed to use.\n2. Records are kept for a purpose, and the purpose decides what is kept, which is why the gaps in a collection are often more informative than its holdings.\n3. A gap tells you what the institution did not expect to be asked about, and that expectation is a fact about the institution.\n4. The historian who works in such a collection is therefore reading the filing policy as much as the files.",
      options: [],
      answerText: "2314",
      traps: [
        "2341",
        "2134",
        "3214"
      ],
      explanation: "Key Concept: A general principle, a specific implication about gaps, a further implication about what a gap reveals, and a conclusion about method.\nStep-by-Step Solution: Sentence 2 states the governing principle and must open. Sentence 3 develops the point made at its end about gaps being informative. Sentence 1 offers a further generalisation about completeness, and its \"also\" in the sense of an additional oddity depends on 3 having established that gaps carry information. Sentence 4's \"therefore\" closes by naming the historian's practice.\nExam Trap: Sentence 1 reads like an opening aphorism, and candidates often lead with it; but its irony depends on knowing that gaps are informative, which sentence 3 supplies only after sentence 2."
    },
    {
      id: 'vnc3-j4',
      topic: 'Para-jumbles',
      prompt: "1. Two reviews of the same evidence can therefore disagree without either being careless, if they weighted the studies differently before they began.\n2. A systematic review is often described as the most objective form of evidence, because it states in advance how studies will be selected.\n3. That statement is the review's strength and also its exposure, since the rule is chosen by people and a different rule is a different review.\n4. This is not a scandal, but it does mean that a published protocol is a description of a method rather than a guarantee of a conclusion.",
      options: [],
      answerText: "2314",
      traps: [
        "2341",
        "3214",
        "2134"
      ],
      explanation: "Key Concept: Definition, then a qualification of the definition, then a general consequence, then a measured summary of what that consequence means.\nStep-by-Step Solution: Sentence 2 introduces the subject and cannot be preceded. Sentence 3's \"That statement\" refers to the pre-stated selection rule in 2. Sentence 1 then draws out the consequence, and its \"therefore\" follows from the fact that the rule is chosen. Sentence 4's \"This is not a scandal\" gathers together the position just reached.\nExam Trap: Sentence 4 reads like a closing reassurance and is indeed last, but candidates place it after 1 believing \"This\" refers to disagreement; it refers to the whole situation described in 1 and 3, which is why 1 must precede it."
    },
    {
      id: 'vnc3-j5',
      topic: 'Para-jumbles',
      prompt: "1. The metal in a phone is not lost when the phone is thrown away; it is dispersed, which is a different problem with a different cost.\n2. Recycling a material profitably requires it to arrive in a concentration high enough to be worth extracting.\n3. A device that has been shredded and mixed into a waste stream has been diluted, and dilution is what makes recovery uneconomic rather than impossible.\n4. This is why the design of a product, and not only the diligence of its owner, determines whether its materials can come back.",
      options: [],
      answerText: "2134",
      traps: [
        "2143",
        "2314",
        "1234"
      ],
      explanation: "Key Concept: A condition for recycling, the observation that a discarded phone fails it, an explanation of why, and a conclusion about design.\nStep-by-Step Solution: Sentence 2 states the necessary condition and opens. Sentence 1 then applies it to the phone by contrasting loss with dispersal. Sentence 3 explains why dispersal defeats recovery, using \"dilution\" which follows from \"dispersed\". Sentence 4's \"This is why\" closes with the design implication.\nExam Trap: Sentence 3 and sentence 1 both discuss concentration, and swapping them is the common error; but \"a device that has been shredded\" describes a process that the word \"dispersed\" in sentence 1 has already introduced."
    }
  ];

  /* =====================================================================
   * Registration. Every item is validated here, at load time, rather than
   * being left for a probe to discover after publication.
   * =================================================================== */

  function mcq(base) {
    add({
      id: base.id,
      topic: base.topic,
      qtype: 'mcq',
      difficulty: base.difficulty || 'IPMAT Indore · 2025–26 pattern',
      passage: base.passage || undefined,
      prompt: base.prompt,
      options: base.options,
      answer: base.answer,
      evidence: base.evidence || undefined,
      explanation: base.explanation
    });
  }

  function pj(base) {
    add({
      id: base.id,
      topic: 'Para-jumbles',
      qtype: 'pj',
      difficulty: 'IPMAT Indore · 2025–26 pattern · typed answer',
      prompt: base.prompt,
      answerText: base.answerText,
      traps: base.traps,
      explanation: base.explanation
    });
  }

  function block(items, passage, topic) {
    items.forEach(function (q) {
      mcq({
        id: q.id,
        topic: topic,
        passage: passage,
        prompt: q.prompt,
        options: q.options,
        answer: q.answer,
        evidence: q.evidence,
        explanation: q.explanation
      });
    });
  }

  block(P9A_Q, P9A, 'Reading Comprehension');
  block(P9B_Q, P9B, 'Reading Comprehension');
  block(P9D_Q, P9D, 'Conversation analysis');
  P9_C.forEach(mcq);
  P9_S.forEach(mcq);
  P9_V.forEach(mcq);
  P9_J.forEach(pj);




  /* =====================================================================
   * PAPER 10 — passage A: the example that taught too much
   * =================================================================== */

  var P10A = [
    "Every discipline teaches with examples that are simpler than its subject, and the simplification is usually invisible to the people teaching. A first course in mechanics begins with a block on a plane with no friction. The frictionless plane is not a claim about the world; it is a device for isolating one relationship, and the isolation is the whole point. What is worth noticing is what the example teaches in addition to the relationship, because that part is taught without ever being examined.",
    "The frictionless plane teaches that the interesting quantities are the ones that survive when a complication is deleted. A student who learns mechanics this way learns a method -- strip the situation until the relation appears -- and also learns a habit of attention in which friction, air, wear and noise are the parts of a problem that come after the real problem. For a great many engineering questions this is exactly right. For the questions that matter most in practice it is often backwards: friction is the phenomenon, not the nuisance, if you are designing a brake or a bearing.",
    "The difficulty is not that the example is wrong. It is that an example carries its assumptions in a form that cannot be argued with, because the assumptions never appear as claims. A textbook that wrote \"assume no friction, which will be a serious distortion for the rest of this chapter\" would be doing something unusual and, in my experience, something better. Students remember the sentence that admits a limit far longer than the derivation that hides one.",
    "This is why the most valuable thing a teacher can do with a canonical example is not to present it cleanly but to break it in front of the class. Take the block off the plane, add the friction, and watch which of the results survive. The ones that survive were about the structure of the situation. The ones that do not were about the example. Distinguishing those two is the skill the discipline actually wants, and it is never taught by an example that is presented as though it had no choices in it."
  ].join("\n\n");

  var P10A_Q = [
    {
      id: 'vnc4-p1a',
      prompt: "The author's main concern about the frictionless plane is that it",
      options: ["presents a false picture of how physical bodies actually behave in the world.", "is too difficult for students who have not studied the mathematics of motion.", "encourages students to distrust the simplifying assumptions physics needs.", "teaches an unexamined habit of attention alongside the relation it isolates."],
      answer: 3,
      evidence: "what the example teaches in addition to the relationship, because that part is taught without ever being examined",
      explanation: "Key Concept: The objection is not to simplification as such but to the part of the lesson that is never inspected.\nStep-by-Step Solution: The author grants that the plane isolates a relationship usefully and that the method is right for many engineering questions, so the complaint cannot be that the model is false or that simplification is bad. What concerns him is the accompanying habit -- that friction and noise are what comes after the real problem -- which the quoted phrase names. Difficulty for unprepared students is never raised.\nExam Trap: The word \"wrong\" appears in paragraph three, which makes the first option tempting, but the author denies it in the same sentence: the difficulty is not that the example is wrong."
    },
    {
      id: 'vnc4-p1b',
      prompt: "The author says a textbook that named the distortion would be doing something \"better\". The claim is that",
      options: ["textbooks currently suppress limitations in order to cover more material.", "a derivation is only as good as the assumptions printed beside it.", "students retain an admitted limitation more readily than a concealed one.", "teachers should replace canonical examples with realistic engineering cases."],
      answer: 2,
      evidence: "Students remember the sentence that admits a limit far longer than the derivation that hides one.",
      explanation: "Key Concept: The sentence following the claim supplies its reason, and the reason is about what students retain.\nStep-by-Step Solution: The author gives his ground immediately: an admitted limit is remembered longer than a derivation that hides one, which is the third option. No motive about coverage is attributed to textbooks; the second option converts a point about memory into a principle of derivation; the fourth contradicts his view that the canonical example is valuable when broken.\nExam Trap: The second option sounds like a rigorous maxim and is hard to disagree with, which is why it attracts; but the passage makes a claim about teaching, not about the logic of derivations."
    },
    {
      id: 'vnc4-p1c',
      prompt: "According to the passage, the example's assumptions are hard to argue with because they",
      options: [
        "are mathematical rather than verbal, and so resist ordinary objection.",
        "are chosen by the discipline's authorities and are not open to students.",
        "never appear as statements that a reader could examine or reject.",
        "change between textbooks, so no single criticism can settle them."
      ],
      answer: 2,
      evidence: "the assumptions never appear as claims",
      explanation: "Key Concept: The author locates the difficulty in the form in which assumptions are conveyed, not in their content.\nStep-by-Step Solution: He writes that an example carries its assumptions \"in a form that cannot be argued with, because the assumptions never appear as claims\", which is the third option almost verbatim. The assumptions are not described as mathematical, authoritative, or inconsistent between books.\nExam Trap: The first option borrows the passage's distinction between a relationship and a claim, but the author never suggests mathematics resists objection; he suggests an unstated assumption does."
    },
    {
      id: 'vnc4-p1d',
      prompt: "The author recommends breaking a canonical example in front of a class because",
      options: ["students find the collapse of an expected result memorable and motivating.", "it prepares students for the engineering problems the example cannot describe.", "the corrected example is more useful than the clean one for later coursework.", "it shows which results depended on the situation and which on the example."],
      answer: 3,
      evidence: "The ones that survive were about the structure of the situation. The ones that do not were about the example.",
      explanation: "Key Concept: The stated purpose of breaking the example is diagnostic, and the author names the diagnostic test explicitly.\nStep-by-Step Solution: The surviving results were about the structure of the situation and the others about the example, and distinguishing the two is the skill the discipline wants. That is the fourth option. Motivation, preparation for practical engineering, and later utility are plausible but unstated benefits.\nExam Trap: The fourth option is close to the author's remark that the method is right for some engineering questions, but the recommendation's reason is epistemological -- separating structure from artefact -- rather than vocational."
    },
    {
      id: 'vnc4-p1e',
      prompt: "Which of the following would the author regard as an instance of the problem he describes?",
      options: ["A chemistry course that states at the outset which of its models are approximations.", "A statistics course that teaches the normal distribution before the binomial.", "A physics course that derives a result twice, once with and once without friction.", "An economics course that teaches supply and demand with no mention of its conditions."],
      answer: 3,
      evidence: "taught without ever being examined",
      explanation: "Key Concept: The problem is an assumption conveyed as though it were part of the subject rather than a limitation of the example.\nStep-by-Step Solution: An economics course that teaches a relation with no mention of its conditions has exactly the structure the author criticises: the assumption never appears as a claim. The first and fourth options do what he recommends; the third is a question of syllabus order that the passage does not discuss.\nExam Trap: The third option describes breaking the example, which the author praises, so it is the opposite of the problem; a candidate in a hurry may read \"with and without friction\" as the frictionless distortion itself."
    },
    {
      id: 'vnc4-p1f',
      prompt: "The passage's argument depends on the distinction between",
      options: ["teaching a method and teaching a subject's accumulated results.", "physics as it is practised and physics as it is taught to beginners.", "an example that is memorable and one that is mathematically exact.", "a simplification that is stated and one that is left unstated."],
      answer: 3,
      evidence: "A textbook that wrote \"assume no friction, which will be a serious distortion",
      explanation: "Key Concept: The whole argument turns on whether an assumption is made visible, not on whether it is made.\nStep-by-Step Solution: The frictionless plane is acceptable when its distortion is named and corrosive when it is not, and the remedy is to state the limitation or break the example openly. Every other distinction in the options appears only incidentally or not at all.\nExam Trap: The fourth option is supported by one sentence about engineering practice, used to show that the simplified example is sometimes appropriate -- a concession, not the axis of the argument."
    }
  ];

  /* =====================================================================
   * PAPER 10 — passage B: what it takes for a language to live
   * =================================================================== */

  var P10B = [
    "It is a commonplace that a language dies when its last speaker does, and the commonplace is wrong in a way that matters for how we spend money on languages. A language can have no native speakers and still be used every day: recited, argued in, taught, and composed in. Sanskrit is the obvious case, and it is not an isolated one. What such languages lack is not speakers but a community for whom the language is the unmarked medium of ordinary life.",
    "The distinction is worth insisting on because the two kinds of loss call for different remedies. When a language has a shrinking population of speakers who use it at home, the useful intervention is support for transmission -- nursery schooling, broadcasting, work that can be done in the language, and the ordinary dignities that make a parent speak it to a child. When a language has already lost that population, transmission is no longer available as a remedy, and the language enters a different economy, in which it survives on institutions: liturgy, scholarship, law, curriculum.",
    "Institutional survival is real survival and it is also a narrower kind. A language kept alive by schools and rituals is kept in a register -- formal, often archaic, and often the register of a text rather than of an argument about what to have for dinner. Nobody should pretend that this is the same as a language a child learns without being taught. But the reverse pretence is also common, that a language no longer spoken at home is dead and that resources spent on it are sentimental.",
    "There is a further point that the record-keeping obscures. Languages are counted, in the great inventories, by the number of speakers, and that figure is collected by asking people what they speak. A language with two thousand fluent readers and no household transmission may return a smaller count than a language with ten thousand people who report it and speak it rarely. The number is a measure of identification as much as of use, which means the ranking it produces is not a ranking of vitality, and the money that follows the ranking is following the wrong figure."
  ].join("\n\n");

  var P10B_Q = [
    {
      id: 'vnc4-p2a',
      prompt: "The author says the commonplace about language death is wrong because",
      options: [
        "languages can be recited and composed in long after their last native speaker.",
        "the number of native speakers is difficult to establish in most countries.",
        "a language used daily needs institutions rather than a community of speakers.",
        "most languages described as dead have small but growing populations of learners."
      ],
      answer: 0,
      evidence: "A language can have no native speakers and still be used every day: recited, argued in, taught, and composed in.",
      explanation: "Key Concept: The passage's correction is empirical before it is evaluative: the commonplace misdescribes what is happening.\nStep-by-Step Solution: The counter-example is stated directly -- no native speakers, still used daily for recitation, argument, teaching and composition -- which is the first option. The second raises a measurement problem discussed later for a different purpose; the third inverts the argument by denying that a community matters; the fourth attributes growth to such languages, which is not claimed.\nExam Trap: The second option appears in the last paragraph and a candidate who has read that far may import it here, but the reason the commonplace is wrong is that daily use outlasts native speakers."
    },
    {
      id: 'vnc4-p2b',
      prompt: "The passage distinguishes two kinds of language loss in order to",
      options: [
        "show that one kind is more regrettable than the other and deserves more funding.",
        "argue that institutional support is a poor substitute for transmission at home.",
        "establish that the appropriate remedy depends on which kind has occurred.",
        "explain why so few languages have been revived in the modern period."
      ],
      answer: 2,
      evidence: "the two kinds of loss call for different remedies",
      explanation: "Key Concept: The author states the purpose of the distinction in the sentence that introduces it.\nStep-by-Step Solution: The distinction is worth insisting on precisely because \"the two kinds of loss call for different remedies\", after which a remedy is named for each. That is the third option. He explicitly refuses to rank the two kinds, so the first is wrong; he defends institutional survival rather than disparaging it, so the second is wrong; revival success rates are not discussed.\nExam Trap: The first option matches the emotional register of the third paragraph, which laments that institutional survival is narrower, but the author immediately warns against both pretensions and so declines the ranking."
    },
    {
      id: 'vnc4-p2c',
      prompt: "The phrase \"a different economy\" in the second paragraph suggests that",
      options: ["languages without home transmission are funded mainly by commercial publishers.", "such languages become more valuable as objects of study than as means of speech.", "the conditions of survival change, not that survival has ended.", "the cost of maintaining them is borne by institutions rather than by families."],
      answer: 2,
      evidence: "in which it survives on institutions: liturgy, scholarship, law, curriculum",
      explanation: "Key Concept: The metaphor of an economy is about the conditions under which something continues, not about money.\nStep-by-Step Solution: The sentence says the language \"enters a different economy, in which it survives on institutions\", so survival continues under altered conditions -- the third option. Publishers are not mentioned; study is not ranked above speech; and although institutions carry the cost, the metaphor's point is the change in the conditions of survival rather than the identity of the payer.\nExam Trap: The fourth option takes \"economy\" financially, which the list of institutions makes sound plausible; but the list is of registers of use, and the paragraph's argument is that the language still lives."
    },
    {
      id: 'vnc4-p2d',
      prompt: "The author's attitude to languages surviving only in institutional registers is best described as",
      options: [
        "accepting the loss of ordinary use while rejecting the conclusion that it is death.",
        "confident that scholarship and liturgy will eventually restore household transmission.",
        "indifferent, since the passage is concerned with measurement rather than with loss.",
        "pessimistic, holding that such a language is already beyond any useful support."
      ],
      answer: 0,
      evidence: "Institutional survival is real survival and it is also a narrower kind.",
      explanation: "Key Concept: The author holds two things at once, and the sentence joining them with \"and also\" is where his position is visible.\nStep-by-Step Solution: He grants that a register-bound language is narrower than one learned at home -- the concession -- and refuses the inference that it is therefore dead or unworthy of money. That is the first option. He predicts no restoration, claims no indifference, and does not despair.\nExam Trap: The first clause of the quoted sentence is the concession, and a candidate reading only that clause will choose the last option; the second clause, and the paragraph after it, refuse that conclusion."
    },
    {
      id: 'vnc4-p2e',
      prompt: "The passage's criticism of speaker counts is that such counts",
      options: ["are collected by institutions with an interest in reporting higher numbers.", "are unavailable for precisely those languages that most need support.", "understate the number of people who read a language but do not speak it.", "measure how people identify themselves at least as much as how they use a language."],
      answer: 3,
      evidence: "The number is a measure of identification as much as of use",
      explanation: "Key Concept: The objection is to what the figure measures, not to who collects it or to its availability.\nStep-by-Step Solution: The figure is \"a measure of identification as much as of use\", which is the fourth option, and the mechanism is given: the question asks people what they speak. No institutional bias is alleged, the data are not said to be missing, and the example given is of a count that may be too high rather than too low.\nExam Trap: The third option is attractive because the passage gives an example of readers undercounted, but that example shows the figure tracks reporting, not that there is a general undercount."
    },
    {
      id: 'vnc4-p2f',
      prompt: "Which of the following would the author most likely support?",
      options: [
        "Allocating language funding by the number of speakers a language currently reports.",
        "Directing support to household transmission wherever any speakers remain at home.",
        "Funding languages in proportion to the size of their written literature.",
        "Assessing vitality by whether a language is used for ordinary domestic purposes."
      ],
      answer: 3,
      evidence: "What such languages lack is not speakers but a community for whom the language is the unmarked medium of ordinary life.",
      explanation: "Key Concept: The recurring criterion is use in ordinary life rather than the size of a population.\nStep-by-Step Solution: What a language lacks is the unmarked medium of ordinary life, and the closing criticism is that funding follows a count that does not track vitality -- so assessing vitality by domestic use is what the argument supports. The first option is the practice criticised; the second is right for one of the two cases only, applied universally; the third uses a criterion never mentioned.\nExam Trap: The second option is drawn from the author's own recommendation, which makes it hard to reject, but he offers it precisely where transmission is still possible, and the passage insists the two cases need different remedies."
    }
  ];

  /* =====================================================================
   * PAPER 10 — the host-guest dialogue: what a recommendation narrows
   * =================================================================== */

  var P10D = [
    "Host: You have argued that a recommendation system is a theory of taste, and that the theory is doing more work than anyone admits. That sounds like a claim about power rather than about software.",
    "Guest: It is a claim about persuasion, which is a milder thing, though not a small one. The system does not tell you what to like. It tells you what is available to like, in a form that arrives before you have formed an intention. That is a different act, and the difference is easy to miss because the interface presents itself as a mirror. It says, here is what people like you enjoyed.",
    "Host: But it is a mirror, in a sense. Those are real preferences it is summarising.",
    "Guest: They are real, and they were collected under a condition worth naming. A preference recorded after a menu has been arranged is a choice among the things on the menu. If I only ever see eleven kinds of film, the record of what I watch is a faithful record of what I chose, and it is not evidence about what I would have chosen from a larger shelf. The data are honest and the inference from them is not.",
    "Host: Surely people find things they would never have found otherwise. That is the usual defence, and it seems true.",
    "Guest: It is true, and I do not want to deny it. The defence is that discovery happens. My reply is that discovery happens inside a boundary that the system set, and that a boundary can be widened or narrowed without anyone deciding to widen or narrow it. Nobody at the company sits down and rules that a genre shall be neglected. What happens is that the genre performs poorly on the measure, and the measure is the thing that decides.",
    "Host: So your objection is to the measure.",
    "Guest: My objection is to a measure being treated as a description. A measure is a choice of what to count. Once a business is organised around one, the choice stops looking like a choice, and the people inside the business are usually the last to be able to see it. That is not a conspiracy. It is what happens to any institution that is honest about its numbers."
  ].join("\n\n");

  var P10D_Q = [
    {
      id: 'vnc4-d1',
      prompt: "The guest prefers \"persuasion\" to \"power\" because she wants to",
      options: ["deny that recommendation systems have any effect on what their users choose.", "argue that companies are less responsible for their algorithms than critics claim.", "describe an influence that operates before a preference has been formed.", "restrict her claim to systems that recommend cultural products like films."],
      answer: 2,
      evidence: "It tells you what is available to like, in a form that arrives before you have formed an intention",
      explanation: "Key Concept: The substitution of terms marks a claim about timing and mechanism, not a retreat from criticism.\nStep-by-Step Solution: She calls persuasion \"a milder thing, though not a small one\" and then specifies it: the system presents options before an intention exists. That is the third option. She does not deny effects, does not reduce responsibility -- she is explicitly critical of the measure -- and does not limit her scope to films, which appear only as her example.\nExam Trap: \"Milder\" invites the reading that she is softening her charge, and the third option is built on that; but she says immediately that mildness is not smallness."
    },
    {
      id: 'vnc4-d2',
      prompt: "The host's remark that the system is \"a mirror, in a sense\" is answered by the guest with the claim that",
      options: ["users frequently misreport the preferences they believe themselves to have.", "a mirror cannot be trusted because it reflects the tastes of other people.", "recommendation data are systematically corrupted by commercial incentives.", "the preferences are real but were elicited from a restricted set of options."],
      answer: 3,
      evidence: "A preference recorded after a menu has been arranged is a choice among the things on the menu.",
      explanation: "Key Concept: The guest concedes the premise and attacks the inference, so her reply is neither agreement nor denial.\nStep-by-Step Solution: She grants that the preferences \"are real\" and adds the condition under which they were collected -- a choice among the items on the menu. That is the fourth option. She does not accuse users of misreporting, does not say mirrors are untrustworthy in general, and explicitly declines the corrupted-data reading by calling the data honest.\nExam Trap: The last option matches the tone of a critique of technology companies and is the most tempting, but she says the data are honest and the inference is not, which acquits the data."
    },
    {
      id: 'vnc4-d3',
      prompt: "When the guest says \"the data are honest and the inference from them is not\", she means that",
      options: [
        "the data have been collected accurately but do not support conclusions about wider taste.",
        "the data have been manipulated, though not deliberately, by the collection method.",
        "the inferences are honest and the data are not, which is the reverse of the usual charge.",
        "both the data and the inference are sound, but they are reported misleadingly."
      ],
      answer: 0,
      evidence: "it is not evidence about what I would have chosen from a larger shelf",
      explanation: "Key Concept: The distinction separates the accuracy of a record from what the record can license.\nStep-by-Step Solution: Her example is a faithful record of choices made from eleven options, which is not evidence about a larger shelf; the record is accurate and the extrapolation is not. That is the first option. She does not allege manipulation, does not reverse the charge, and does not say both are sound.\nExam Trap: The second option uses her own word \"honest\" against her and sounds like a subtle version of the same point, but manipulation, however unintended, would make the data dishonest, which she denies."
    },
    {
      id: 'vnc4-d4',
      prompt: "The guest's answer about discovery suggests that the boundary of what is recommended",
      options: ["is set deliberately by executives who decide which genres to favour.", "cannot be observed by anyone, including the company's own engineers.", "widens over time as more users join and more data accumulate.", "is an unintended consequence of measuring performance on one figure."],
      answer: 3,
      evidence: "the genre performs poorly on the measure, and the measure is the thing that decides",
      explanation: "Key Concept: The guest contrasts a deliberate decision with an emergent one and locates the cause in the measure.\nStep-by-Step Solution: She says explicitly that nobody rules that a genre shall be neglected; what happens is that it performs poorly on the measure. That is the fourth option. She denies the first outright. She says those inside are the last to see the choice, not that nobody can observe it, and makes no claim that the boundary widens.\nExam Trap: The fourth option is close, because those inside are \"the last to be able to see it\", but last is not never, and she offers her own critique as an outsider precisely because it can be seen."
    },
    {
      id: 'vnc4-d5',
      prompt: "Her final claim, that a measure stops looking like a choice, implies that",
      options: [
        "measures should be chosen by people outside the organisation that uses them.",
        "organisations should publish several measures so that no single one dominates.",
        "a decision embedded in routine becomes invisible as a decision to those inside it.",
        "quantitative measures are unsuitable for businesses whose products are cultural."
      ],
      answer: 2,
      evidence: "the choice stops looking like a choice",
      explanation: "Key Concept: The claim is a general observation about institutions and routines, and the conclusion should stay at that level.\nStep-by-Step Solution: A choice of what to count is made once and then disappears into practice, which is the third option. She recommends nothing about external appointment, does not propose multiple measures, and denies that her objection applies only to cultural products by saying it is what happens to any institution honest about its numbers.\nExam Trap: The fourth option follows from the films example and the word \"cultural\", but her closing sentence universalises the point, which rules out restricting it to cultural businesses."
    },
    {
      id: 'vnc4-d6',
      prompt: "The guest's closing remark, \"That is not a conspiracy. It is what happens to any institution that is honest about its numbers,\" functions to",
      options: [
        "withdraw the criticism she has been making of the recommendation system.",
        "generalise her objection while removing the need to allege bad intent.",
        "concede that the company's conduct is defensible and the boundary harmless.",
        "transfer the argument from recommendation systems to business in general."
      ],
      answer: 1,
      evidence: "It is what happens to any institution that is honest about its numbers.",
      explanation: "Key Concept: The sentence widens the scope and removes a moral accusation at the same time, so the correct option must hold both.\nStep-by-Step Solution: \"Any institution\" widens the claim and \"not a conspiracy\" removes intent, which is the second option. She does not withdraw the criticism, does not call the boundary harmless, and does not abandon recommendation systems, since the remark concludes the point she has been making about them.\nExam Trap: The absence of a conspiracy can be read as exculpation, which is what the third option does, but exculpating intent is not the same as withdrawing the objection."
    }
  ];

  var P10_C = [
    {
      id: 'vnc4-c01',
      topic: 'Paragraph Completion',
      prompt: "A firm introduces a hotline so that staff can report concerns about safety without going through a manager. Reports rise sharply in the first quarter. Management concludes that the culture has improved. It has concluded that the reporting channel is working. ______",
      options: [
        "The rise in reports is evidence that safety problems have become more frequent.",
        "Whether the culture has improved is a question the report count cannot answer.",
        "Hotlines are an inefficient way of gathering information about safety.",
        "Managers should be removed from the safety reporting process entirely."
      ],
      answer: 1,
      explanation: "Key Concept: The paragraph distinguishes a measure of a mechanism from a measure of the outcome the mechanism was introduced for.\nStep-by-Step Solution: Reports rising show the channel is used, not that the workplace is safer, and the paragraph says exactly that in its fourth sentence. The second option names the gap. The first misreads the rise as a rise in incidents; the third and fourth are reforms the paragraph has not argued for.\nExam Trap: The first option is the natural but wrong inference and is the one management is at risk of making; the paragraph's point is that the count cannot decide the question at all."
    },
    {
      id: 'vnc4-c02',
      topic: 'Paragraph Completion',
      prompt: "An ancient text survives in three manuscripts, each copied by a different scribe, each containing errors. An editor does not choose the best manuscript. She treats no manuscript as authoritative and reconstructs a text that none of them contains. ______",
      options: [
        "The three manuscripts are therefore of equal value and any of them may be printed.",
        "Scribes in the ancient world were less accurate than modern copyists.",
        "The reconstructed text is a hypothesis about a document that no longer exists.",
        "Manuscripts should be dated before they are collated with one another."
      ],
      answer: 2,
      explanation: "Key Concept: The paragraph describes a method whose output is an inference rather than a recovery, and the conclusion should say so.\nStep-by-Step Solution: If the editor produces a text no manuscript contains, the product is a construction, which is the third option. The first contradicts the rejection of choosing among manuscripts. The second is an unsupported comparison. The fourth is a procedural remark that does not follow from the contrast drawn.\nExam Trap: The third option is often resisted because \"hypothesis\" sounds like a demotion of scholarly work, but the paragraph's point is that the editor's text is an inference from evidence, and inferences are hypotheses."
    },
    {
      id: 'vnc4-c03',
      topic: 'Paragraph Completion',
      prompt: "Two cities with the same population can report very different rates of road deaths, and the difference is frequently not in their driving but in their roads. A street designed for thirty kilometres an hour produces different injuries from an identical street signed for fifty. The sign is cheap and the redesign is not, which is why the sign is more common. ______",
      options: [
        "Drivers should be fined more heavily for exceeding the posted limit.",
        "Reported death rates are unreliable because cities classify deaths differently.",
        "The cheaper intervention is preferred even when it is the less effective one.",
        "Road design is a matter for engineers rather than for elected officials."
      ],
      answer: 2,
      explanation: "Key Concept: The last two sentences set up a cost comparison, and the conclusion should name the consequence of following the cheaper option.\nStep-by-Step Solution: The sign is cheap and the redesign is not, \"which is why the sign is more common\", so cost and not effect is deciding, which is the third option. Fines, classification and professional jurisdiction are not in the paragraph.\nExam Trap: The second option is a real problem in road statistics and so sounds informed, but the paragraph contrasts two policies within a city, not the reliability of the reported rate."
    },
    {
      id: 'vnc4-c04',
      topic: 'Paragraph Completion',
      prompt: "A museum label that says an object is \"of unknown date\" is often accurate and almost never complete, because unknown is a word about the museum's records and not about the object. What is unknown is which of several possible dates applies, and each possibility corresponds to a different account of where the object came from. ______",
      options: [
        "Museums should therefore remove uncertain dates from their labels.",
        "The uncertainty is itself information and should be described rather than hidden.",
        "Objects of unknown date are usually forgeries whose origin cannot be established.",
        "Dating methods have improved enough that unknown dates are now rare."
      ],
      answer: 1,
      explanation: "Key Concept: The paragraph argues that a blank in the record is a statement about possibilities, so the conclusion should treat it as content.\nStep-by-Step Solution: If each possible date implies a different provenance, naming the uncertainty tells the reader something about the object, which is the second option. Removing dates would hide that; the third asserts forgery without support; the fourth is a claim about the state of the discipline that the paragraph does not make.\nExam Trap: The fourth option sounds like a reasonable observation about progress in archaeology, but the paragraph argues about what a label should say, not about how often uncertainty occurs."
    },
    {
      id: 'vnc4-c05',
      topic: 'Paragraph Completion',
      prompt: "A firm that asks customers to rate a service out of five will receive ratings clustered at four and five, and will conclude that its service is good. The scale is doing part of the work. A customer who is merely satisfied has no way of saying so, because the difference between satisfied and delighted is not available in the instrument. ______",
      options: [
        "Customer surveys should ask open questions instead of scaled ones.",
        "The distribution of answers is a property of the scale as much as of the service.",
        "A five-point scale is too coarse to measure satisfaction accurately.",
        "Customers tend to rate generously when they believe a person will be punished."
      ],
      answer: 1,
      explanation: "Key Concept: The paragraph's claim is that an instrument shapes the answers it collects, so the conclusion concerns what the distribution is measuring.\nStep-by-Step Solution: Since the scale cannot distinguish satisfied from delighted, the cluster at four and five reflects the instrument, which is the second option. The first and third propose better instruments, which the paragraph does not argue for. The fourth introduces a fear of consequences never mentioned.\nExam Trap: The third option is attractive because the paragraph does criticise the scale's granularity, but its point is not that five points is too few; it is that the distribution cannot be read as a verdict on the service."
    },
    {
      id: 'vnc4-c06',
      topic: 'Paragraph Completion',
      prompt: "The first map of a river is drawn by someone who has travelled it, and the second by someone who has read the first. Errors in the first map are copied into the second, and their authority increases in the copying, because the second map is usually drawn more carefully and looks more finished. ______",
      options: [
        "Later maps should be checked against the earliest available survey.",
        "The appearance of precision is not evidence that a map has been verified.",
        "Rivers change course frequently enough to make early maps unreliable.",
        "A map drawn from travel is always more accurate than one drawn from documents."
      ],
      answer: 1,
      explanation: "Key Concept: The paragraph traces a mechanism by which error acquires authority, and the conclusion should name the misleading appearance.\nStep-by-Step Solution: The second map is more careful and more finished while inheriting the first map's mistakes, so finish is not verification, which is the second option. The first is a procedure the paragraph does not recommend; the third introduces a fact about rivers; the fourth overstates a contrast into a rule.\nExam Trap: The first option reads like practical advice and follows from the mechanism, but the paragraph makes a point about how authority is produced rather than proposing a checking policy."
    },
    {
      id: 'vnc4-c07',
      topic: 'Paragraph Completion',
      prompt: "A gardener who waters a plant every day may be watering it less than one who waters it weekly. Frequent shallow watering reaches only the surface roots, which then have no reason to grow deeper, and the plant becomes dependent on the watering it receives. ______",
      options: [
        "Plants should be watered in the evening rather than during the day.",
        "The frequency of watering is a poor guide to the amount of water delivered.",
        "Rainwater is more beneficial to garden plants than tap water.",
        "Deep-rooted plants are generally more resistant to drought than shallow ones."
      ],
      answer: 1,
      explanation: "Key Concept: The paragraph sets up a counter-example to an intuitive measure, and the conclusion should state what the counter-example shows about that measure.\nStep-by-Step Solution: Daily watering can deliver less than weekly watering, so counting sessions does not count water, which is the second option. Time of day, water source and drought resistance are absent from the paragraph.\nExam Trap: The fourth option is true and is the reason deep roots matter, which makes it feel like the conclusion; but the paragraph uses that fact to make a point about measurement, and the conclusion has to be about the measurement."
    },
    {
      id: 'vnc4-c08',
      topic: 'Paragraph Completion',
      prompt: "A committee asked to design a process will produce one that works for the cases its members can imagine. The cases they cannot imagine are not argued against; they are simply absent from the discussion, and so they are absent from the process. ______",
      options: [
        "Committees should include members with experience of unusual cases.",
        "A process is a record of what its designers thought of, not of what can happen.",
        "Most organisational failures are caused by processes designed too quickly.",
        "Written procedures are less adaptable than unwritten practice."
      ],
      answer: 1,
      explanation: "Key Concept: The argument is that an omission leaves no trace in the artefact, so the artefact cannot be read as complete.\nStep-by-Step Solution: Since unimagined cases were never argued against and never appear, the process records its designers' imagination, which is the second option. The first is a remedy, not a conclusion. The third imports a cause of failure not discussed, and the fourth compares unwritten practice, which is not done.\nExam Trap: The first option is a sensible response to the problem and many candidates will choose it, but the paragraph is still characterising the artefact, and a recommendation would need one more step of argument."
    },
    {
      id: 'vnc4-c09',
      topic: 'Paragraph Completion',
      prompt: "A dictionary of a language with no written tradition is compiled by fieldworkers who must decide where one word ends and the next begins. The decision is not given by the language. It is made so that the dictionary can be printed, and once made it is taught in schools as though it were a fact about the language. ______",
      options: [
        "Fieldwork should be conducted by speakers of the language rather than outsiders.",
        "Languages without writing are more difficult to describe than written ones.",
        "A descriptive convention can harden into an orthodoxy that the language never had.",
        "Dictionaries of unwritten languages should not be produced at all."
      ],
      answer: 2,
      explanation: "Key Concept: The paragraph describes a working decision becoming an apparent fact, and the conclusion should name that transformation.\nStep-by-Step Solution: A choice made to allow printing is later taught as a fact about the language, which is the third option. The first raises the fieldworkers' identity, which the paragraph does not; the second is a difficulty claim; the fourth draws a prohibition the author would not support, since the dictionary is treated as an achievement with a cost.\nExam Trap: The second option is supported by the opening and so feels safe, but the point is not that such languages are harder to describe; it is that a description can be mistaken for the thing described."
    },
    {
      id: 'vnc4-c10',
      topic: 'Paragraph Completion',
      prompt: "An insurance scheme that charges everyone the same premium will attract those who expect to claim and repel those who do not. The pool that remains is riskier than the population it was drawn from, which justifies a higher premium, which drives out more of the careful. ______",
      options: [
        "Premiums should be set by the state rather than by insurers.",
        "The scheme will fail unless membership is made compulsory.",
        "The carelessness of the insured is the main cause of rising premiums.",
        "A uniform price can destroy the market it was meant to make fair."
      ],
      answer: 3,
      explanation: "Key Concept: The paragraph traces a spiral, and the conclusion should name the outcome rather than prescribe a fix.\nStep-by-Step Solution: The mechanism ends with the careful driven out and the pool deteriorating, so a uniform price undermines the scheme, which is the fourth option. The second is a remedy that would interrupt the spiral but is not what the paragraph concludes. The first is a policy not discussed, and the third misattributes the cause to individual behaviour rather than to selection.\nExam Trap: The second option is the standard textbook fix for this problem, which makes it very attractive; but the paragraph stops at describing the spiral, and a conclusion must follow from where the argument stops."
    }
  ];

  var P10_S = [
    {
      id: 'vnc4-s01',
      topic: 'Error correction',
      prompt: "The number of applications received by the department have doubled since the advertisement was revised.",
      options: ["has doubled", "have been doubling", "were doubled", "are doubling"],
      answer: 0,
      explanation: "Key Concept: The subject is \"the number\", which is singular, not \"applications\".\nStep-by-Step Solution: \"The number of ...\" takes a singular verb, while \"a number of ...\" takes a plural one. Here the subject is the number itself, so \"has doubled\" is required. \"Have been doubling\" keeps the plural and adds an aspect the sentence does not need; \"were doubled\" is plural and passive; \"are doubling\" is plural and present.\nExam Trap: The plural noun \"applications\" sits immediately before the verb and pulls the ear towards a plural verb, which is the trap this construction sets in every exam that tests it."
    },
    {
      id: 'vnc4-s02',
      topic: 'Error correction',
      prompt: "If the proposal would have been accepted, the construction would have begun last spring.",
      options: ["had been accepted", "has been accepted", "was accepted", "would be accepted"],
      answer: 0,
      explanation: "Key Concept: A counterfactual conditional pairs \"if\" with the past perfect and the result with \"would have\".\nStep-by-Step Solution: The result clause is \"would have begun\", so the condition must be past perfect: \"if the proposal had been accepted\". \"Has been accepted\" and \"was accepted\" use tenses that do not pair with a past counterfactual; \"would be accepted\" repeats the modal in the condition, which English does not do.\nExam Trap: Because \"would have\" already appears later in the sentence, \"would have been\" in the condition sounds symmetrical and correct; the symmetry is exactly what the rule forbids."
    },
    {
      id: 'vnc4-s03',
      topic: 'Error correction',
      prompt: "The two researchers each believe that their own method is the only one capable of producing results that can be replicated.",
      options: [
        "each believes that their own method is",
        "each believes that his or her own method are",
        "each believe that their own method is",
        "each believes their own method being"
      ],
      answer: 0,
      explanation: "Key Concept: \"Each\" is singular and takes a singular verb; the pronoun that follows is a separate question.\nStep-by-Step Solution: The sentence as printed is correct: \"each\" governs the singular \"believes\", and \"their\" is the accepted singular they. The second option breaks agreement between \"method\" and \"are\"; the third makes \"each\" plural; the fourth removes the finite verb from the clause.\nExam Trap: Candidates who know \"each is singular\" often correct \"their\" to \"his or her\" and in doing so leave \"method are\", introducing one error while fixing a usage that is not an error."
    },
    {
      id: 'vnc4-s04',
      topic: 'Error correction',
      prompt: "Rarely a committee produces a report that is read by anyone outside the department that commissioned it.",
      options: [
        "Rarely does a committee produce",
        "Rarely a committee does produce",
        "Rarely produces a committee",
        "Rarely a committee has produced"
      ],
      answer: 0,
      explanation: "Key Concept: A negative adverb placed first requires subject-auxiliary inversion.\nStep-by-Step Solution: With \"rarely\" at the front the auxiliary must precede the subject: \"Rarely does a committee produce\". The second option leaves the auxiliary after the subject; the third places the main verb before the subject without an auxiliary, which English does not do here; the fourth changes the tense and keeps the faulty order.\nExam Trap: The third option looks like inversion because a verb does precede the subject, but inversion moves the auxiliary, and with no auxiliary present one must be supplied by \"does\"."
    },
    {
      id: 'vnc4-s05',
      topic: 'Error correction',
      prompt: "The professor, along with two of her doctoral students, are presenting the findings at the conference in March.",
      options: ["is presenting", "are to present", "were presenting", "have presented"],
      answer: 0,
      explanation: "Key Concept: \"Along with\" introduces a parenthetical addition and does not make the subject plural.\nStep-by-Step Solution: The subject is \"the professor\", singular, so the verb is \"is presenting\". The remaining options are all plural forms. The phrase set off by commas exists to signal that the students accompany rather than join the subject.\nExam Trap: The plural \"students\" comes just before the verb and the sentence describes a group presenting together, so a plural verb sounds natural; but \"along with\" is not \"and\"."
    }
  ];

  var P10_V = [
    {
      id: 'vnc4-v01',
      topic: 'Vocabulary in context',
      prompt: "The reviewer was ______ in her praise: two hundred words on a single paragraph, and barely a sentence on the other three hundred pages.",
      options: ["lavish", "grudging", "perfunctory", "even-handed"],
      answer: 0,
      explanation: "Key Concept: The colon gives two facts, and the word must fit both -- abundant attention on one part, and near silence on the rest.\nStep-by-Step Solution: \"Lavish\" means given in great quantity, which describes two hundred words on one paragraph. \"Grudging\" is its opposite. \"Perfunctory\" means done without care, which contradicts the detailed attention. \"Even-handed\" is ruled out by the imbalance the colon describes.\nExam Trap: \"Perfunctory\" is chosen by readers who take the neglect of three hundred pages as the main fact, but the colon leads with the abundance, and that is what the blank has to name."
    },
    {
      id: 'vnc4-v02',
      topic: 'Vocabulary in context',
      prompt: "For years the two departments worked on ______ projects, meeting only when a grant application required a joint signature.",
      options: ["concurrent", "disparate", "adjacent", "collaborative"],
      answer: 1,
      explanation: "Key Concept: The participial clause defines the relationship -- contact only when paperwork obliged it.\nStep-by-Step Solution: \"Disparate\" means essentially different, which fits two departments whose work met only for a signature. \"Concurrent\" means happening at the same time, which says nothing about relation. \"Adjacent\" is about physical position. \"Collaborative\" is the opposite of what the clause describes.\nExam Trap: \"Concurrent\" is tempting because two departments do work simultaneously, and simultaneity is part of the picture; but the sentence's point is separation, not timing."
    },
    {
      id: 'vnc4-v03',
      topic: 'Vocabulary in context',
      prompt: "The chair's summary was so ______ that two members who had voted differently both left believing they had won.",
      options: ["decisive", "ambiguous", "verbose", "candid"],
      answer: 1,
      explanation: "Key Concept: The result clause is the evidence -- opposed members both reading victory into one document.\nStep-by-Step Solution: \"Ambiguous\" means admitting more than one interpretation, which is exactly what allows two opposed readings. \"Decisive\" would settle the question. \"Verbose\" is about length. \"Candid\" means frank, which is the opposite of a summary that conceals its own meaning.\nExam Trap: \"Verbose\" fits a long summary and readers sometimes infer confusion from length, but the sentence says nothing about length and everything about opposed readings."
    }
  ];

  var P10_I = [
    {
      id: 'vnc4-i01',
      topic: 'Idioms',
      prompt: "The consultants' report was ______: it recommended that the department be restructured, and that the restructuring be managed by the consultants.",
      options: ["a double-edged sword", "a shot in the dark", "a counsel of perfection", "a self-serving conclusion"],
      answer: 3,
      explanation: "Key Concept: The colon names the two recommendations, and the second one benefits the body that wrote the first.\nStep-by-Step Solution: The report recommends its own author for the work, so the phrase must name an argument that serves the arguer, which is \"self-serving\". \"A shot in the dark\" means a guess without information. \"A counsel of perfection\" means advice too ideal to follow. \"A double-edged sword\" means something with both benefits and drawbacks, which the sentence does not describe.\nExam Trap: \"A double-edged sword\" fits the grammar and captures the idea that one recommendation cuts two ways, but the sentence's point is that the second recommendation benefits the consultants, not that it carries a cost."
    },
    {
      id: 'vnc4-i02',
      topic: 'Idioms',
      prompt: "The new director inherited a department where every process had been designed by the previous incumbent, and she spent her first year ______ before she could change anything.",
      options: ["fighting shy of the problem", "learning the ropes", "burying the hatchet", "sitting on the fence"],
      answer: 1,
      explanation: "Key Concept: The clause before the blank explains why the first year had to be spent before any change could be made.\nStep-by-Step Solution: \"Learning the ropes\" means acquiring familiarity with how things work, which is what a new director with no knowledge of inherited processes must do first. \"Fighting shy of\" means avoiding. \"Burying the hatchet\" means ending a quarrel, and no quarrel is mentioned. \"Sitting on the fence\" means refusing to take sides.\nExam Trap: \"Fighting shy of the problem\" shares the cautious tone of a first year spent before changing anything, but the sentence explains the delay as a need to understand, not to avoid."
    },
    {
      id: 'vnc4-i03',
      topic: 'Idioms',
      prompt: "The committee's finding that no single manager was responsible was widely read as an attempt to ______, since the failures had occurred on one manager's watch.",
      options: ["draw a line under the affair", "give the manager the benefit of the doubt", "pass the buck", "let sleeping dogs lie"],
      answer: 2,
      explanation: "Key Concept: The countervailing fact -- the failures happened on one watch -- is supplied to show that the finding moves responsibility away from where it belongs.\nStep-by-Step Solution: \"Passing the buck\" means shifting responsibility to someone else, which is what the committee is accused of by declining to name the manager. \"Drawing a line under\" means closing the matter. \"Giving the benefit of the doubt\" would be believing the manager innocent on thin evidence, which is not the charge. \"Letting sleeping dogs lie\" means leaving a matter undisturbed.\nExam Trap: \"Giving the manager the benefit of the doubt\" sounds generous and therefore plausible as a criticism, but it exonerates the manager rather than shifting blame, and the sentence accuses the committee of the latter."
    },
    {
      id: 'vnc4-i04',
      topic: 'Idioms',
      prompt: "The agency's assurance that the delay was a one-off was ______, coming three weeks after an identical delay on the same route.",
      options: ["wide of the mark", "out of the frying pan", "on the back foot", "hard to swallow"],
      answer: 0,
      explanation: "Key Concept: The participial clause supplies a fact that contradicts the assurance, and the idiom must name the contradiction.\nStep-by-Step Solution: \"Wide of the mark\" means not accurate, which is what an identical earlier delay makes of the claim that this one was unique. \"Out of the frying pan\" needs a following \"into the fire\". \"On the back foot\" means at a disadvantage in a contest. \"Hard to swallow\" means difficult to believe, which is close, but the sentence establishes that the assurance is false rather than merely difficult to accept.\nExam Trap: \"Hard to swallow\" is the idiom most often chosen here because the sentence concerns belief, but the evidence does not make the claim difficult to believe; it makes it wrong."
    }
  ];

  var P10_J = [
    {
      id: 'vnc4-j1',
      topic: 'Para-jumbles',
      prompt: "1. A measurement taken before a policy and one taken after it will differ for many reasons, and the policy is only one of them.\n2. The evaluation of a policy usually begins with a comparison of the state of the world before and after it was introduced.\n3. Everything else that changed in the same period is bundled into that difference, and the bundle can easily be larger than the effect being looked for.\n4. This is why serious evaluations look for a comparison group rather than a comparison in time.",
      options: [],
      answerText: "2134",
      traps: ["2143", "2314", "1234"],
      explanation: "Key Concept: The passage states a standard practice, identifies what that practice cannot separate, and then draws a methodological conclusion.\nStep-by-Step Solution: Sentence 2 introduces the practice and must open. Sentence 1 follows because \"a measurement taken before\" and \"one taken after\" presuppose the before-and-after comparison just described. Sentence 3's \"that difference\" refers to the difference named in 1. Sentence 4's \"This is why\" closes on the consequence.\nExam Trap: Sentence 1 reads like a general principle and candidates often lead with it, but its definite article -- \"a measurement taken before a policy\" -- assumes a policy evaluation already introduced, which only sentence 2 provides."
    },
    {
      id: 'vnc4-j2',
      topic: 'Para-jumbles',
      prompt: "1. The materials in a building are chosen for their behaviour in the first decade, and most of the building's life happens afterwards.\n2. A structure is usually designed against the loads it will carry when it is new and full.\n3. Concrete continues to strengthen for years, steel corrodes from the day it is exposed, and timber moves with the seasons in a way no drawing anticipates.\n4. The interesting engineering, in other words, begins after the calculations have been signed off.",
      options: [],
      answerText: "2134",
      traps: ["2143", "2314", "1243"],
      explanation: "Key Concept: A design assumption, the fact that life outlasts the assumption, the specific behaviours, and a summary.\nStep-by-Step Solution: Sentence 2 states the design assumption and opens. Sentence 1 contrasts it with the building's later life. Sentence 3 supplies the three examples of what happens in that later life, and its list corresponds to the three materials. Sentence 4's \"in other words\" summarises the position reached.\nExam Trap: Sentence 3 and sentence 1 could be reversed on a first reading, since both concern time; but \"moves with the seasons\" elaborates the long life described in 1 rather than introducing it."
    },
    {
      id: 'vnc4-j3',
      topic: 'Para-jumbles',
      prompt: "1. A committee that must be unanimous will produce findings that nobody objects to, which is not the same as findings that are true.\n2. Groups are often praised for reaching consensus, and consensus is treated as a sign that a question has been settled well.\n3. The pressure is not to lie but to soften, and a softened finding is one that no member has to defend against a colleague.\n4. This is why the most useful records of a deliberation are often the minutes that preserve the dissent.",
      options: [],
      answerText: "2314",
      traps: ["2134", "2341", "3241"],
      explanation: "Key Concept: A belief about consensus, the mechanism that makes it unreliable, the specific route it takes, and a conclusion about records.\nStep-by-Step Solution: Sentence 2 introduces the belief and must open. Sentence 3 explains the mechanism, and its \"The pressure\" refers back to the unanimity requirement established by that belief. Sentence 1 states the upshot about unanimity and truth. Sentence 4's \"This is why\" then closes with the practical consequence.\nExam Trap: Sentence 1 is an aphorism and looks like an opening; but \"a committee that must be unanimous\" introduces a condition that sentence 3 then explains, so 1 must follow 3."
    },
    {
      id: 'vnc4-j4',
      topic: 'Para-jumbles',
      prompt: "1. The cost of a delay is not paid by whoever caused it, which is why delays accumulate in systems nobody is accountable for.\n2. In a queue, the person who is served late is rarely the person who arrived late.\n3. This separation of cause from cost is the ordinary condition of most shared infrastructure, from roads to hospitals.\n4. The externality is not a failure of the system; it is the system working as designed for everyone who is not delayed.",
      options: [],
      answerText: "2134",
      traps: ["2143", "1243", "2413"],
      explanation: "Key Concept: A concrete observation, its generalisation into a principle, the scope of that principle, and a final qualification.\nStep-by-Step Solution: Sentence 2 gives the concrete case and opens. Sentence 1 generalises it, and depends on the queue example. Sentence 3 then extends the point to shared infrastructure, which is what \"This separation\" refers to. Sentence 4 qualifies the conclusion.\nExam Trap: Sentence 3's \"This separation\" could be thought to refer forward to 4, but the separation is between cause and cost, which sentence 1 establishes, so 3 must follow 1."
    },
    {
      id: 'vnc4-j5',
      topic: 'Para-jumbles',
      prompt: "1. A standard that is met by everyone tells you nothing about who is better, and a standard that is met by nobody tells you nothing about who can learn.\n2. An examination is an instrument for ranking, and a ranking requires that the thing measured vary across the people measured.\n3. The design problem is therefore to pitch the difficulty where the measure discriminates, which is a fact about the candidates and not about the subject.\n4. This is an uncomfortable conclusion for a discipline that would rather believe its examinations measure understanding.",
      options: [],
      answerText: "2134",
      traps: ["2143", "2314", "1234"],
      explanation: "Key Concept: The purpose of an examination, the condition that purpose requires, the design consequence, and the discomfort it causes.\nStep-by-Step Solution: Sentence 2 states what an examination is for and opens. Sentence 1 spells out the requirement that the measured thing must vary. Sentence 3's \"therefore\" follows from 1 and names the design problem. Sentence 4 comments on why the conclusion is unwelcome, and its \"uncomfortable conclusion\" must come last.\nExam Trap: Sentence 1 and sentence 2 both concern variation, and reversing them is the common error; but sentence 1's \"a standard that is met by everyone\" applies the principle stated in 2."
    }
  ];


  block(P10A_Q, P10A, 'Reading Comprehension');
  block(P10B_Q, P10B, 'Reading Comprehension');
  block(P10D_Q, P10D, 'Conversation analysis');
  P10_C.forEach(mcq);
  P10_S.forEach(mcq);
  P10_V.forEach(mcq);
  P10_I.forEach(mcq);
  P10_J.forEach(pj);



  /* ---------------------------------------------------------------------
   * Join the VARC practice stream, the same way src/varc-sectionals.js
   * does. The catalogue, the Sectional tab and the examiner all read
   * DATA.practice, so registering anywhere else leaves the paper invisible.
   * ------------------------------------------------------------------- */
  DATA.practice = DATA.practice || [];
  var stream = null;
  for (var s = 0; s < DATA.practice.length; s++) {
    if (DATA.practice[s].stream === 'VARC') { stream = DATA.practice[s]; break; }
  }
  if (!stream) {
    stream = { id: 'varc', stream: 'VARC', title: 'Verbal Ability & Reading Comprehension', groups: [] };
    DATA.practice.push(stream);
  }
  stream.groups = stream.groups || [];

  function shelfFor(paper) {
    for (var g = 0; g < stream.groups.length; g++) {
      if (stream.groups[g].group === paper.group) return stream.groups[g];
    }
    stream.groups.push({ group: paper.group, blurb: '', items: [] });
    return stream.groups[stream.groups.length - 1];
  }

  PAPERS.forEach(function (paper) {
    var group = shelfFor(paper);
    if (group.items.some(function (it) { return it.id === paper.id; })) return;
    var missing = paper.ids.filter(function (id) { return !BANK[id]; });
    if (missing.length) throw new Error('VARC Indore: ' + paper.id + ' is missing ' + missing.join(', '));
    group.items.push({
      id: paper.id,
      kind: 'sectional',
      title: paper.title,
      subtitle: paper.subtitle,
      questionCount: paper.ids.length,
      durationMin: paper.durationMin,
      subject: 'VARC',
      category: 'VARC',
      subcategory: 'Mixed',
      subtopicGroup: paper.group,
      correct: 4,
      negative: 1,
      negativeSA: 0,
      locked: false,
      note: paper.note,
      mix: paper.mix,
      pattern: paper.pattern,
      difficulty: 'Sectional · IIM Indore 2025–26 pattern · 40 MCQ + 5 typed',
      stream: 'VARC',
      sections: [{
        key: 'main',
        short: 'VARC',
        label: paper.title,
        // 40 MCQs and 5 typed para-jumbles, every one at +4 / -1: a typed
        // answer is exempt only in a quant short-answer section, which this
        // is not. Declared 'mixed' so the engine offers a text box.
        qtype: 'mixed',
        count: paper.ids.length,
        durationMin: paper.durationMin,
        questionIds: paper.ids
      }]
    });
  });

  Object.keys(BANK).forEach(function (id) {
    if (BANK[id].qtype === 'sa' && !Array.isArray(BANK[id].traps)) {
      throw new Error('VARC Indore: typed item ' + id + ' has no recorded wrong orders');
    }
    DATA.bank[id] = BANK[id];
  });

  // Right answer positions, in order, for the pair: 20/20/20/20 exactly. A
  // paper whose key favours one column is guessable, and the probe checks the
  // spread, so it is audited here rather than assumed.
  var pos = [0, 0, 0, 0];
  PAPERS.forEach(function (p) {
    p.ids.forEach(function (id) {
      var q = BANK[id];
      if (q && q.qtype === 'mcq' && Number.isInteger(q.answer)) pos[q.answer] += 1;
    });
  });

  window.ORBIT_VARC_INDORE = {
    papers: PAPERS.length,
    questions: added,
    answerPositions: pos
  };

})();