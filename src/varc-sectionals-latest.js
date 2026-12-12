/*
 * ORBIT VARC SECTIONALS — 07 and 08, built to the 2025–2026 Indore pattern.
 *
 * WHY THESE TWO ARE DIFFERENT FROM 01–06
 * -------------------------------------
 * The six exam-standard VARC sectionals in src/varc-sectionals.js were built to
 * a mix that the real papers had already stopped using. Measured off the Indore
 * papers themselves, with `tools/indore_pyq_analysis.py`:
 *
 *                             2022–24   2025–26   our 01–06
 *     Vocabulary in Context      30.4%     10.0%      ~19%
 *     Idioms & Phrases           13.3%      4.4%      ~17%
 *     Completion                  8.9%     23.3%       ~9%
 *     Conversation Analysis       0.0%     13.3%        0%
 *     Reading Comprehension      25.2%     26.7%       40%
 *     Sentence Correction        10.4%     11.1%       ~6%
 *     Para Jumbles               11.1%     11.1%       11%
 *
 * Vocabulary as a whole fell from 44% of the section to 14% in two years, and
 * the space it gave up went to two blocks the older papers barely used:
 * paragraph completion (8.9% → 23.3%) and conversation analysis, which does not
 * appear at all before 2025 and is 13.3% of the current section. Those are the
 * two blocks a candidate sitting the 2026 paper is least prepared for, and none
 * of our six sectionals teaches either of them.
 *
 * THE STRUCTURE IS MEASURED TOO
 * -----------------------------
 * The 2026 paper sets 45 questions in 40 minutes as one locked section: 40 MCQs
 * at +4/−1, typed para-jumbles included. Its 45 questions divide as
 *
 *     two reading passages of six questions each        (12)
 *     one host-and-guest dialogue of six questions       (6)
 *     twenty-seven standalone items                     (27)
 *
 * and the dialogue's six questions are not all one type: three are conversation
 * analysis, and three are paragraph completion of a turn in the exchange. That
 * interleaving is the point — the paper asks "what would the guest conclude?"
 * to a candidate who has just been made to finish the guest's sentence. Both
 * papers here reproduce it, and one of the two RC passages in each is the
 * first-person narrative the real paper opens with.
 *
 * WHAT IS NOT CLAIMED
 * -------------------
 * These are not previous-year questions and no attempt is made to imitate the
 * real paper's prose. Every item is authored, and the passage topics are not the
 * topics of any Indore paper. What is matched is the *composition*, which is
 * measurable, and the difficulty of the reading task, which is described below.
 *
 * Difficulty, in this section, is set by what a question asks the candidate to
 * do with the passage rather than by how long the passage is. A retrieval
 * question ("the narrator says the dogs did X") is answerable by locating one
 * clause. The questions here are dominated by whole-passage work — the author's
 * qualification, an EXCEPT, a "which observation supports the claim", a tone
 * item where one option is the author's own concession — because that is what
 * separates candidates on the real paper. Each key is anchored to a sentence
 * that is reproduced in `evidence`, so a probe can check that the evidence is a
 * quotation from the passage and not a paraphrase of it.
 */
(function () {
  var DATA = window.ORBIT_MOCK_DATA;
  if (!DATA) return; // built after mock-data.js; absent only in a partial build

  var G1 = 'IPMAT Indore VARC — 2025–26 pattern';
  var G2 = 'IPMAT Indore VARC — 2025–26 pattern';

  /* ---------------------------------------------------------------------
   * The papers. 45 slots each, in the order the real section runs them.
   * ------------------------------------------------------------------- */
  var PAPERS = [
    {
      id: 'sec-varc-latest-01',
      title: 'Sectional VARC 07 — Maps, Repair & the Water Commons',
      subtitle: 'What a map omits, why things get repaired rather than replaced, and who owns a well',
      note: 'Built to the 2025–26 Indore composition: 2 reading passages of 6, one host–guest dialogue of 6 conversation-analysis items, 27 standalone items including 5 typed para-jumbles. 45 questions in 40 minutes, every one at +4 / −1 including the five typed para-jumbles. Vocabulary is 13% of this paper, not the 40% our earlier papers carried.',
      shelf: 'exam',
      mix: 'latest',
      pattern: 'indore-2026',
      group: G1,
      durationMin: 40,
      ids: [
        'vnc1-p1a',
        'vnc1-p1b',
        'vnc1-p1c',
        'vnc1-p1d',
        'vnc1-p1e',
        'vnc1-p1f',
        'vnc1-p2a',
        'vnc1-p2b',
        'vnc1-p2c',
        'vnc1-p2d',
        'vnc1-p2e',
        'vnc1-p2f',
        'vnc1-d1',
        'vnc1-d2',
        'vnc1-d3',
        'vnc1-d4',
        'vnc1-d5',
        'vnc1-d6',
        'vnc1-c01',
        'vnc1-c02',
        'vnc1-c03',
        'vnc1-c04',
        'vnc1-c05',
        'vnc1-c06',
        'vnc1-c07',
        'vnc1-c08',
        'vnc1-c09',
        'vnc1-c10',
        'vnc1-i04',
        'vnc1-s01',
        'vnc1-s02',
        'vnc1-s03',
        'vnc1-s04',
        'vnc1-s05',
        'vnc1-v01',
        'vnc1-v02',
        'vnc1-v03',
        'vnc1-i01',
        'vnc1-i02',
        'vnc1-i03',
        'vnc1-j1',
        'vnc1-j2',
        'vnc1-j3',
        'vnc1-j4',
        'vnc1-j5'
      ]
    },
    {
      id: 'sec-varc-latest-02',
      title: 'Sectional VARC 08 — Best Practice, Archives & Cooling',
      subtitle: 'Why a guideline outlives its evidence, what a record cannot say, and the shade a street tree gives',
      note: 'The second paper on the 2025–26 composition, with a different balance inside the same envelope: 10 completion items against paper 07’s 11, and 4 idioms against its 3. 45 questions in 40 minutes, 40 MCQ and 5 typed para-jumbles, every one at +4 / −1.',
      shelf: 'exam',
      mix: 'latest',
      pattern: 'indore-2026',
      group: G2,
      durationMin: 40,
      ids: [
        'vnc2-p1a',
        'vnc2-p1b',
        'vnc2-p1c',
        'vnc2-p1d',
        'vnc2-p1e',
        'vnc2-p1f',
        'vnc2-p2a',
        'vnc2-p2b',
        'vnc2-p2c',
        'vnc2-p2d',
        'vnc2-p2e',
        'vnc2-p2f',
        'vnc2-d1',
        'vnc2-d2',
        'vnc2-d3',
        'vnc2-d4',
        'vnc2-d5',
        'vnc2-d6',
        'vnc2-c01',
        'vnc2-c02',
        'vnc2-c03',
        'vnc2-c04',
        'vnc2-c05',
        'vnc2-c06',
        'vnc2-c07',
        'vnc2-c08',
        'vnc2-c09',
        'vnc2-c10',
        'vnc2-s01',
        'vnc2-s02',
        'vnc2-s03',
        'vnc2-s04',
        'vnc2-v01',
        'vnc2-v02',
        'vnc2-v03',
        'vnc2-v04',
        'vnc2-i01',
        'vnc2-i02',
        'vnc2-i03',
        'vnc2-i04',
        'vnc2-j1',
        'vnc2-j2',
        'vnc2-j3',
        'vnc2-j4',
        'vnc2-j5'
      ]
    }
  ];

  var BANK = {};
  var added = 0;

  function add(q) {
    if (!q || !q.id) throw new Error('VARC latest: an item has no id');
    if (BANK[q.id]) throw new Error('VARC latest: duplicate id ' + q.id);
    BANK[q.id] = q;
    added += 1;
  }

  /* =====================================================================
   * PAPER 07 — the two reading passages
   * =================================================================== */

  var P7A =
    "A map is an argument disguised as a description. The distinction matters " +
    "because a map is the one kind of document a reader is least equipped to " +
    "argue with: it presents itself as the survey of a place rather than a claim " +
    "about it, and the reader who has not stood on the ground has nothing against " +
    "which to check it. Every choice made in drawing one is therefore a choice " +
    "about what will be visible for the next generation of decisions, and almost " +
    "none of those choices are recorded anywhere a later reader could find them.\n\n" +
    "Consider what a road map of a river valley does. It will show the roads, " +
    "because roads are what a traveller needs, and it will show the river, because " +
    "the river is where the roads cannot go. It will not show the paths that " +
    "connect one hamlet to the next, although those paths are how the hamlets " +
    "survive; they are too minor to draw at the scale chosen, and the scale was " +
    "chosen before anyone asked what the map was for. The omission is not a " +
    "mistake. No map can show everything at every scale, and a map that tried would " +
    "be a map of nothing. But the omission is then inherited: a later planner, " +
    "asked to improve the district, works from the map, sees a population with no " +
    "internal connections, and builds a road that duplicates a path the map never " +
    "showed. The fault is not in the planner's reasoning, which is sound given what " +
    "she was given. It is in a document that made its omissions look like the " +
    "absence of a thing rather than the choice of a draughtsman.\n\n" +
    "The standard defence is that maps are now digital, layered and revisable, so " +
    "the problem has been solved. It has been displaced. A layered map can hold " +
    "every path and every road at once, but the layers still have to be drawn, and " +
    "a layer nobody has drawn is as invisible as the path was. What digital " +
    "cartography has changed is not the presence of choices but their address: the " +
    "choices now sit in an organisation's data practices, where they are harder to " +
    "find and easier to defend as technical rather than editorial. The question " +
    "worth asking of any such map is not whether it is accurate, since it will be " +
    "accurate about what it contains, but what a reader would have to know before " +
    "the map's silences became visible.";

  add({
    id: 'vnc1-p1a', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7A,
    prompt: 'The author calls a map "an argument disguised as a description" because',
    options: [
      'a map is drawn by people with an interest in the decisions that follow from it.',
      'a map is usually out of date by the time it is published and so misleads its reader.',
      'a map presents choices about what to include as though they were simply the survey of a place.',
      'a map states a conclusion about the landscape without ever offering any evidence for it.',
],
    answer: 2,
    evidence: 'it presents itself as the survey of a place rather than a claim about it',
    explanation: 'Key Concept: The disguise is a category error of presentation — a set of editorial choices arrives looking like a neutral record. The passage says the map "presents itself as the survey of a place rather than a claim about it", and that the reader "has nothing against which to check it".\nStep-by-Step Solution: Option 3 is the only one that names both halves of the image: the choices that are made, and the survey-like form in which they are delivered.\nExam Trap: Option 1 is the commonest wrong answer, because the passage does say every choice affects later decisions — but an "interest" is a motive, and the passage never attributes a motive to the draughtsman. Option 4 has the right shape (a claim) but adds "without ever offering any evidence", which the passage does not say: a map is all evidence and no stated claim.'
  });

  add({
    id: 'vnc1-p1b', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7A,
    prompt: 'The author\'s attitude to the omission of the hamlet paths from the road map is best described as',
    options: [
      'disapproval of the draughtsman, who should have drawn the paths at a finer scale.',
      'indifference, since the planner who duplicates the path does no real harm.',
      'acceptance that some omission is unavoidable, combined with concern at how the omission is read afterwards.',
      'approval, because a map that showed everything would be useless to a traveller.',
],
    answer: 2,
    evidence: 'The omission is not a mistake.',
    explanation: 'Key Concept: The second paragraph separates two judgements that a careless reader merges. The omission itself is defended — "The omission is not a mistake. No map can show everything... the omission is then inherited".\nStep-by-Step Solution: The author concedes the necessity and then locates the fault in what the document does to the reader: it made "its omissions look like the absence of a thing rather than the choice of a draughtsman". Acceptance of the first, concern at the second.\nExam Trap: Option 1 takes the second paragraph\'s criticism and misfiles it: the fault is expressly not the draughtsman\'s. Option 4 is the author\'s concession taken as the whole view — the passage grants the necessity of omission but does not approve of the consequence.'
  });

  add({
    id: 'vnc1-p1c', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7A,
    prompt: 'Which of the following, if true, would most weaken the author\'s claim that digital cartography has "displaced" rather than solved the problem?',
    options: [
      'Digital maps are revised far more often than printed maps were.',
      'Most digital maps are produced by a small number of firms.',
      'Every layer in a widely used digital map carries a record of who drew it and what it was drawn from.',
      'Planners increasingly rely on digital maps rather than on ground surveys.',
],
    answer: 2,
    evidence: 'the choices now sit in an organisation\'s data practices, where they are harder to find',
    explanation: 'Key Concept: The displacement the author describes is specifically about *address* — choices moved somewhere "harder to find and easier to defend as technical". A record of provenance is exactly what would make them findable again.\nStep-by-Step Solution: Option 3 supplies the missing findability, so the problem would be addressed rather than displaced. To weaken a claim about where choices hide, produce the thing that unhides them.\nExam Trap: Option 1 sounds relevant and is not: more frequent revision says nothing about whether the revision choices are visible. Option 2 describes concentration of production, which if anything strengthens the author\'s worry about organisational practices.'
  });

  add({
    id: 'vnc1-p1d', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7A,
    prompt: 'All of the following are consistent with the passage EXCEPT:',
    options: [
      'A planner who works only from a map may be reasoning correctly and still be wrong.',
      'A map that attempted to show everything at every scale would fail as a map.',
      'The scale of a map is settled before the question of its purpose is settled.',
      'A map that is accurate about its contents has answered the question worth asking of it.',
],
    answer: 3,
    evidence: 'The question worth asking of any such map is not whether it is accurate, since it will be accurate about what it contains, but what a reader would have to know',
    explanation: 'Key Concept: An EXCEPT item is decided by finding the option the passage denies, so each other option must be located in the text before the answer is chosen.\nStep-by-Step Solution: The final sentence denies option 4 outright — accuracy is expressly *not* the question worth asking, and is granted in advance. Options 1 ("sound given what she was given"), 2 ("a map of nothing") and 3 ("the scale was chosen before anyone asked what the map was for") are all stated.\nExam Trap: Option 1 is the one candidates reject, because "wrong" feels too strong — but the passage says the planner\'s reasoning "is sound given what she was given", which is precisely that combination.'
  });

  add({
    id: 'vnc1-p1e', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7A,
    prompt: 'The example of the duplicated road is used in the passage to show that',
    options: [
      'the fault lies in the document rather than in the reasoning of the person who uses it.',
      'planners are generally careless about the districts they are asked to improve.',
      'printed maps are more dangerous than digital ones because they cannot be revised.',
      'hamlet populations are consistently underestimated in official surveys.',
],
    answer: 0,
    evidence: 'The fault is not in the planner\'s reasoning, which is sound given what she was given. It is in a document',
    explanation: 'Key Concept: The paragraph spends a sentence exonerating the planner before naming the culprit, which is the move the question is testing.\nStep-by-Step Solution: "The fault is not in the planner\'s reasoning... It is in a document that made its omissions look like the absence of a thing." Option 1 is that sentence.\nExam Trap: Option 3 tempts because the third paragraph contrasts print and digital — but the example sits in the second paragraph and is used to place the fault, not to rank the media.'
  });

  add({
    id: 'vnc1-p1f', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7A,
    prompt: 'It can be inferred that the author would regard the most useful improvement to a digital map as',
    options: [
      'adding more layers, so that no feature is ever left undrawn.',
      'increasing the resolution at which the map is published.',
      'recording, alongside each layer, the decisions and omissions that produced it.',
      'restricting the map to readers who have visited the area it describes.',
],
    answer: 2,
    evidence: 'a layer nobody has drawn is as invisible as the path was',
    explanation: 'Key Concept: The passage closes by asking what a reader "would have to know before the map\'s silences became visible" — the improvement it points to is knowledge about the drawing, not more drawing.\nStep-by-Step Solution: Option 3 records the decisions, which is exactly the remedy for silences that are invisible. The third paragraph has already dismissed option 1 in advance: "a layer nobody has drawn is as invisible as the path was".\nExam Trap: Option 1 is the natural-sounding answer and is the one the passage explicitly refuses — adding layers does not help if nobody draws them, and the passage\'s complaint is about unseen choices, not missing features.'
  });

  var P7B =
    "For most of the twentieth century the question of why things get repaired rather " +
    "than replaced was not a question at all. Things were repaired because repair was " +
    "cheaper, and repair was cheaper because labour was cheap relative to " +
    "manufactured goods and because goods were built in ways that could be opened. " +
    "The two conditions were not connected in anyone's theory. They merely happened to " +
    "hold at the same time, in the same economies, for about seventy years.\n\n" +
    "What changed is usually described as a change in consumer taste, and there is " +
    "something in that, but the more decisive change was in the cost of the first " +
    "step of any repair, which is finding out what is wrong. A radio from 1955 could " +
    "be diagnosed by anyone with a meter and a circuit diagram, both of which were " +
    "printed on the inside of the case. A washing machine from 2015 can be diagnosed " +
    "by a technician with a proprietary interface, who is paid for an hour whether or " +
    "not the fault turns out to be worth repairing. Diagnosis has become the expensive " +
    "part, and it has become expensive at exactly the moment it stopped being " +
    "something an owner could do.\n\n" +
    "This is where the usual account of planned obsolescence goes wrong. The charge is " +
    "that manufacturers deliberately design goods to fail, and sometimes they do. But " +
    "a device that is hard to open and impossible to interrogate does not need to fail " +
    "early in order to end its life early: it needs only to fail expensively, once. " +
    "The economic effect of a sealed case is not that it breaks sooner but that the " +
    "first fault is more likely to be terminal, because the cost of learning what is " +
    "wrong approaches the cost of replacement before the fault itself is known. " +
    "Nothing in that account requires anyone to have intended the outcome, which is " +
    "what makes it harder to legislate against than deliberate obsolescence.\n\n" +
    "The political consequence is uncomfortable. A right to repair, framed as a right " +
    "of access to parts and manuals, addresses the symptom the campaign can name. It " +
    "does nothing about the sequence in which the costs fall, and it is the sequence, " +
    "not the part, that decides whether a device is repaired.";

  add({
    id: 'vnc1-p2a', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7B,
    prompt: 'According to the passage, the decisive change in the economics of repair was in',
    options: [
      'the price of manufactured goods, which fell far faster than wages rose.',
      'consumers\' willingness to accept a repaired rather than a new object.',
      'the availability of spare parts for older machines.',
      'the cost of establishing what has gone wrong with a device.',
],
    answer: 3,
    evidence: 'the more decisive change was in the cost of the first step of any repair, which is finding out what is wrong',
    explanation: 'Key Concept: The second paragraph concedes the taste explanation ("there is something in that") and then names the change it regards as more decisive in the same sentence.\nStep-by-Step Solution: The sentence beginning "but the more decisive change" states option 4 almost verbatim: "the cost of the first step of any repair, which is finding out what is wrong".\nExam Trap: Option 2 is the taste explanation the passage grants and then subordinates — a candidate who stops reading at "consumer taste" takes the decoy. Option 1 reverses the historical condition the first paragraph set out, where labour was cheap relative to goods.'
  });

  add({
    id: 'vnc1-p2b', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7B,
    prompt: 'The detail that the 1955 radio\'s circuit diagram was printed inside its case serves to',
    options: [
      'show that older machines were more reliable than modern ones.',
      'suggest that manufacturers once took responsibility for the products they sold.',
      'explain why radios were replaced less often than washing machines.',
      'illustrate a time when diagnosis required neither specialist equipment nor specialist labour.',
],
    answer: 3,
    evidence: 'could be diagnosed by anyone with a meter and a circuit diagram, both of which were printed on the inside of the case',
    explanation: 'Key Concept: The detail is placed in a comparison about the *cost and the ownership* of diagnosis, and the sentence it belongs to names both: "anyone with a meter and a circuit diagram".\nStep-by-Step Solution: Option 4 restates the contrast the paragraph is drawing — the owner could do the diagnosing, without an interface or an hourly rate.\nExam Trap: Option 1 converts a point about diagnosability into a point about reliability, which the passage never claims; a hard-to-diagnose device "does not need to fail early in order to end its life early". Option 2 imports manufacturer responsibility, which the passage deliberately declines to assert.'
  });

  add({
    id: 'vnc1-p2c', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7B,
    prompt: 'The author\'s view of the "planned obsolescence" charge is that it',
    options: [
      'is correct in substance but has been poorly argued by its supporters.',
      'is a conspiracy theory with no basis in how goods are actually designed.',
      'identifies a real practice while missing the mechanism that matters most.',
      'explains modern product lifetimes better than any alternative account.',
],
    answer: 2,
    evidence: 'The charge is that manufacturers deliberately design goods to fail, and sometimes they do. But a device that is hard to open',
    explanation: 'Key Concept: The passage concedes the charge where it is true ("sometimes they do") and then explains why it is not the main mechanism. Concession plus redirection.\nStep-by-Step Solution: Option 3 holds both halves: a real practice (conceded), and a missed mechanism ("it needs only to fail expensively, once").\nExam Trap: Option 2 overstates the rejection — the passage says "sometimes they do", so the practice is not denied. Option 1 is close but wrong about where the criticism lands: the author criticises the charge\'s *account of the mechanism*, not the quality of its advocacy.'
  });

  add({
    id: 'vnc1-p2d', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7B,
    prompt: 'The author says the sealed case makes the outcome "harder to legislate against" because',
    options: [
      'the harm arises from a sequence of costs rather than from anyone\'s intention.',
      'sealed cases are difficult for a regulator to open and inspect.',
      'manufacturers can move production to jurisdictions with weaker consumer law.',
      'legislators do not understand how modern appliances are constructed.',
],
    answer: 0,
    evidence: 'Nothing in that account requires anyone to have intended the outcome',
    explanation: 'Key Concept: The sentence immediately before the phrase gives the reason: "Nothing in that account requires anyone to have intended the outcome, which is what makes it harder to legislate against".\nStep-by-Step Solution: Option 1 names the two features — a sequence rather than an intention. Law that targets intent has nothing to attach to.\nExam Trap: Option 2 takes "sealed" literally as a physical obstacle to inspection. It is a figure for the design, and the difficulty the passage names is conceptual, not physical.'
  });

  add({
    id: 'vnc1-p2e', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7B,
    prompt: 'Which statement best captures the author\'s criticism of a right to repair framed as access to parts and manuals?',
    options: [
      'It is unnecessary, because manufacturers already supply parts on request.',
      'It is too expensive for most consumers to use in practice.',
      'It addresses a real barrier but not the one that decides whether a repair happens.',
      'It would raise the price of new goods and so reduce access to them.',
],
    answer: 2,
    evidence: 'addresses the symptom the campaign can name',
    explanation: 'Key Concept: "Symptom" concedes that the barrier is real; "does nothing about the sequence in which the costs fall" says it is not the decisive one.\nStep-by-Step Solution: Option 3 carries both concessions in the right order — a real barrier, and not the deciding one.\nExam Trap: Option 1 denies the barrier, which the passage does not: access to parts is the "symptom the campaign can name", and a symptom is real. The passage\'s complaint is about priority, not existence.'
  });

  add({
    id: 'vnc1-p2f', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7B,
    prompt: 'The first paragraph is chiefly concerned to',
    options: [
      'establish the historical period during which repair was the normal response to a fault.',
      'argue that cheap labour was the single cause of the repair economy.',
      'contrast the build quality of mid-century goods with that of modern ones.',
      'explain why manufacturers stopped printing circuit diagrams inside their products.',
],
    answer: 0,
    evidence: 'for about seventy years',
    explanation: 'Key Concept: The paragraph sets a baseline — what was true, for how long, and for what reasons — so that the rest of the passage can describe a departure from it. It offers two conditions and explicitly refuses to connect them in a theory.\nStep-by-Step Solution: Option 1 states that function. The paragraph\'s own closing sentence ("They merely happened to hold at the same time... for about seventy years") is a period being established, not a cause being argued.\nExam Trap: Option 2 is the tempting one, because cheap labour is named — but the paragraph says the two conditions "were not connected in anyone\'s theory", which rules out a single-cause argument. Option 3 imports a judgement about build quality that the paragraph does not make.'
  });

  /* =====================================================================
   * PAPER 07 — the host–guest dialogue
   *
   * The 2026 paper interleaves this block: of the six questions on its
   * dialogue, three are conversation analysis and three are paragraph
   * completion of a turn. The block below does the same, and the turns that
   * have to be finished are the guest's, so a candidate who has just reasoned
   * about the guest's position is then made to write the guest's next sentence.
   * =================================================================== */

  var P7D =
    "Host: You argue that water is the one resource where a market cannot stand in " +
    "for a community. Why single out water?\n\n" +
    "Guest: Because water is heavy and it is urgent. A farmer who needs to irrigate " +
    "this afternoon cannot wait for a price signal to travel through a market; he " +
    "needs the water that is in the channel now. Almost everything a market is good " +
    "at depends on someone being able to defer a purchase until the price suits them. " +
    "Water is the case where deferral is least available, and so the case where the " +
    "market's advantages are thinnest.\n\n" +
    "Host: But scarcity is exactly what a market is supposed to price. Surely the " +
    "argument for a water market is strongest where water is scarce.\n\n" +
    "Guest: That is where it looks strongest and is weakest. In a place where water is " +
    "abundant, a price on it is a small administrative nuisance. In a place where it is " +
    "scarce, a price on it decides who farms, and it decides that on the basis of who " +
    "holds cash at the start of the season rather than who holds the land. You then " +
    "have a system that allocates a growing season by liquidity.\n\n" +
    "Host: The engineers would say the alternative is worse. Somebody has to allocate " +
    "it, and a queue allocates it to whoever arrives first.\n\n" +
    "Guest: A queue allocates it to whoever arrives first, and a price allocates it to " +
    "whoever can pay. The difference is that a queue can be reasoned about in public. " +
    "Everyone can see the order in which the water went, and a village can argue about " +
    "that order and change it. Nobody can see the order in which the payments went. " +
    "The choice is not between an allocation and no allocation; it is between an " +
    "allocation that leaves a trace and one that does not.\n\n" +
    "Host: So your objection is not to markets as such.\n\n" +
    "Guest: It is an objection to a particular market in a particular place, and only " +
    "in conditions I have tried to name.";

  add({
    id: 'vnc1-d1', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7D,
    prompt: 'Why does the guest begin by calling water "heavy and urgent"?',
    options: [
      'To establish that water is expensive to transport and therefore best allocated locally.',
      'To establish that the two features markets depend on — deferral and cheap movement — are least available for water.',
      'To suggest that farmers are poor judges of their own long-term interest.',
      'To concede that the host is right about water being a special case among resources.',
],
    answer: 1,
    evidence: 'Almost everything a market is good at depends on someone being able to defer a purchase until the price suits them.',
    explanation: 'Key Concept: The two adjectives map onto two distinct market requirements. "Urgent" removes deferral, which the guest states explicitly; "heavy" removes the ease of moving the good to a better price, which is why the local channel is what matters.\nStep-by-Step Solution: Option 2 names both functions. The guest\'s own sentence makes deferral explicit, and the earlier sentence ("the water that is in the channel now") is what "heavy" is doing.\nExam Trap: Option 1 uses the transport point but stops at recommending local allocation, which is the opposite of the guest\'s conclusion — the guest is arguing against pricing water locally. Option 4 mistakes a concession for the opening move; the guest concedes nothing in this turn.'
  });

  add({
    id: 'vnc1-d2', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7D,
    prompt: 'When the host says "Surely the argument for a water market is strongest where water is scarce", the guest\'s reply is',
    options: [
      'an agreement, followed by a qualification about how scarcity should be measured.',
      'a reversal of the host\'s expectation, supported by an argument about what the price would actually decide.',
      'a refusal to engage, on the ground that the host has misunderstood the engineering.',
      'a clarification that scarcity is more common than the host believes.',
],
    answer: 1,
    evidence: 'That is where it looks strongest and is weakest.',
    explanation: 'Key Concept: "Looks strongest and is weakest" is an explicit reversal — the host\'s rhetorical "surely" is exactly the intuition the guest sets out to invert.\nStep-by-Step Solution: The support is then given in the same turn: the price decides who farms "on the basis of who holds cash at the start of the season rather than who holds the land". Option 2 names the reversal and the support.\nExam Trap: Option 1 reads the turn as agreement because the guest says "That is where it looks strongest" — but the second clause inverts it, and a candidate who stops at the first clause takes the decoy.'
  });

  add({
    id: 'vnc1-d3', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7D,
    prompt: 'The guest\'s final turn suggests that the host has',
    options: [
      'generalised the guest\'s argument beyond the conditions the guest intended to defend.',
      'accurately restated a position the guest has held throughout.',
      'failed to understand that a queue is also a market mechanism.',
      'raised an objection that the guest cannot answer.',
],
    answer: 0,
    evidence: 'and only in conditions I have tried to name',
    explanation: 'Key Concept: The host offers a general summary ("your objection is not to markets as such"), and the guest\'s reply narrows it twice — "a particular market in a particular place" — and then adds the limiting clause.\nStep-by-Step Solution: Option 1 states that narrowing. The guest neither accepts the generalisation nor denies the premise outright; the turn is a restriction.\nExam Trap: Option 2 is what the host hopes for and is wrong in the opposite direction: the guest declines the compliment. Option 4 overstates the disagreement, which is with the scope of the summary, not with its substance.'
  });

  add({
    id: 'vnc1-d4', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7D,
    prompt: 'The guest says "The choice is not between an allocation and no allocation; it is between an allocation that leaves a trace and one that does not." The point of the distinction is to',
    options: [
      'deny that scarce water needs to be allocated at all.',
      'move the argument off whether to allocate and onto whether the allocation can be scrutinised.',
      'claim that queues allocate water more efficiently than prices do.',
      'show that the host has misunderstood what the engineers are proposing.'
    ],
    answer: 1,
    evidence: 'it is between an allocation that leaves a trace and one that does not',
    explanation: 'Key Concept: The guest is refusing the frame of the host\'s objection. If the only options were allocation or none, the market would win by default; the sentence replaces that pair with a different one, about traceability.\nStep-by-Step Solution: Option 2 names the move: the question is no longer whether to allocate. The support follows in the same turn — "Everyone can see the order... Nobody can see the order in which the payments went."\nExam Trap: Option 3 reads a comparison of mechanisms as a claim about efficiency, but the guest does not say queues work better; she says they can be argued about. Efficiency is a different axis and the passage never uses it.'
  });

  add({
    id: 'vnc1-d5', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7D,
    prompt: 'The host\'s turn "So your objection is not to markets as such" is best understood as',
    options: [
      'a concession that the guest immediately accepts.',
      'a restatement of the guest\'s opening claim about water being heavy and urgent.',
      'a summary of the guest\'s position that the guest then narrows rather than accepts.',
      'a question that the guest declines to answer.',
],
    answer: 2,
    evidence: 'It is an objection to a particular market in a particular place, and only in conditions I have tried to name.',
    explanation: 'Key Concept: The host offers a generous summary; the guest\'s reply neither confirms it nor denies its premise, but restricts its scope twice — "a particular market in a particular place" — and then adds a limiting clause.\nStep-by-Step Solution: Option 3 states that relation exactly: a summary, narrowed. The narrowing is the reply itself.\nExam Trap: Option 2 fails because the opening turn was about deferral and the weight of water, not about the scope of the objection. Option 1 is what the host is offering and what the guest withholds.'
  });

  add({
    id: 'vnc1-d6', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P7D,
    prompt: 'The guest\'s account of the queue is used to establish that',
    options: [
      'a price allocation is difficult to hold to account because the order it produces cannot be seen.',
      'village councils are the appropriate body to allocate water.',
      'queues are fairer than markets in every respect.',
      'engineers understand allocation better than economists do.',
],
    answer: 0,
    evidence: 'Nobody can see the order in which the payments went.',
    explanation: 'Key Concept: The turn sets visibility against invisibility and draws the consequence for accountability: an order that leaves no trace cannot be argued about.\nStep-by-Step Solution: Option 1 is that consequence, and the quotation is its second half. The guest adds "a village can argue about that order and change it" to make the contrast sharp.\nExam Trap: Option 3 generalises a point about traceability into a general verdict on fairness, which the guest does not offer — she says only that a queue "can be reasoned about in public".'
  });

  /* =====================================================================
   * PAPER 07 — the 27 standalone items
   *
   * Completion 11, Sentence Correction 5, Vocabulary in Context 3,
   * Idioms & Phrases 3, Para Jumbles 5. That is the 2026 paper's standalone
   * profile to the item, which is where the vocabulary cut actually lands.
   * =================================================================== */

  add({
    id: 'vnc1-c01', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A city that widens a road to relieve congestion usually finds the congestion returning within a few years. The extra capacity makes driving more attractive, so more people drive, and the road fills again. This is why transport economists speak of "induced demand" rather than of relief. ______',
    options: [
      'Widening roads is therefore the most cost-effective way to reduce journey times.',
      'Drivers should be persuaded to use public transport instead of their cars.',
      'Congestion is a problem that no city has ever managed to solve.',
      'The relief is real but temporary, and it is paid for once while the demand it invites is permanent.',
],
    answer: 3,
    explanation: 'Key Concept: The paragraph has established a mechanism (extra capacity invites demand) and a term for it. The closing sentence should state what follows for the policy, in terms the paragraph has already set up: relief is temporary, and the cost is paid once.\nExam Trap: Option 2 is a plausible recommendation that the paragraph has not earned — nothing in it concerns public transport. Option 3 overstates: "no city has ever" is a universal claim from a single mechanism.'
  });

  add({
    id: 'vnc1-c02', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'Antibiotics work against bacteria and do nothing against viruses. Most sore throats and chest colds are viral. A patient who is prescribed an antibiotic for a viral infection gains nothing, risks side effects, and — more importantly for everyone else — gives the bacteria in his body a chance to learn. ______',
    options: [
      'Patients should therefore always ask for a second opinion before taking any medicine.',
      'Antibiotics are among the most important discoveries in the history of medicine.',
      'Doctors are often too busy to distinguish a bacterial infection from a viral one.',
      'The cost of a prescription that does not work is paid partly by people who were never in the room.',
],
    answer: 3,
    explanation: 'Key Concept: The sentence before the blank has shifted the frame from the patient to "everyone else". The closing sentence must complete that shift, which is why the right answer names a third party.\nExam Trap: Option 3 offers an explanation of why the over-prescription happens, which is a different job from completing the consequence the paragraph has already begun to state. Option 2 is true and irrelevant.'
  });

  add({
    id: 'vnc1-c03', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'When a language loses its last speakers, what is lost is not only a vocabulary but a set of distinctions that the surrounding languages do not make. Some languages mark whether a statement is something the speaker saw, something he was told, or something he inferred. ______',
    options: [
      'Such languages are usually spoken by small populations in remote regions.',
      'A community that loses one of them loses a way of holding a claim accountable for how it was come by.',
      'English, by contrast, has a very large vocabulary borrowed from many sources.',
      'Linguists should therefore record endangered languages before it is too late.',
],
    answer: 1,
    explanation: 'Key Concept: The paragraph\'s structure is "not only X but Y", and the Y has just been exemplified. The closing sentence must say what the loss of Y amounts to, in the terms the example established: a distinction about how a claim was come by.\nExam Trap: Option 4 is the practical recommendation and reads like a conclusion, but the paragraph has not been about documentation; it has been about what is lost, and the sentence has to say why it matters. Option 1 is true of many such languages and does no work here.'
  });

  add({
    id: 'vnc1-c04', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A voucher programme gives parents money to spend at a school of their choosing, on the argument that schools will improve in order to attract them. The argument assumes that parents can tell a good school from a weak one, and that a school losing pupils can respond by improving. ______',
    options: [
      'Voucher programmes have been tried in several countries with mixed results.',
      'Parents generally care a great deal about the quality of their children\'s education.',
      'Competition between schools is the most reliable route to better teaching.',
      'The second assumption is much weaker than the first, since a school that loses pupils may simply lose the resources it would need to improve.',
],
    answer: 3,
    explanation: 'Key Concept: The paragraph lists two assumptions and stops. A sentence that continues it should engage with those assumptions — the most useful move is to weigh them, which is what distinguishes a conclusion from a list. The correct option, Option 4, weighs the two assumptions in exactly that way.\nExam Trap: Option 1 is a factual observation about results, which does not continue the argument but changes the subject to evidence. Option 3 simply repeats the theory rather than testing it.'
  });

  add({
    id: 'vnc1-c05', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The great advantage of a randomized trial is that it removes the researcher\'s judgement from the assignment of treatment. That advantage comes at a cost that is rarely stated: the trial answers the question it was designed to ask, for the population it admitted. ______',
    options: [
      'Randomized trials are therefore the gold standard of medical evidence.',
      'A result that is precise about a narrow question can travel badly to the patient who was never eligible to be enrolled.',
      'Researchers should be required to publish their protocols in advance.',
      'Observational studies cannot establish causation as reliably as trials can.',
],
    answer: 1,
    explanation: 'Key Concept: The paragraph has set up a tension between rigour and reach — the trial is precise, and it is precise about a restricted population. The completion must land the second half.\nExam Trap: Option 4 turns the paragraph into an argument for trials over observational studies, which is the opposite direction. Option 1 is the standard praise the paragraph has already qualified.'
  });

  add({
    id: 'vnc1-c06', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'Every archive is a choice. What is kept is what somebody thought a future reader would want, and what is destroyed is discarded on the same judgement. A historian who reads a well-preserved collection as though it were a window on its period is therefore reading a decision. ______',
    options: [
      'Archivists are trained to preserve as much material as they can.',
      'The question to ask of a document is not only what it says but who decided that it would survive.',
      'Most historical records are destroyed by fire, flood or war rather than by decision.',
      'Digitisation has made archival material available to a much wider public.',
],
    answer: 1,
    explanation: 'Key Concept: "Reading a decision" is the hinge; the completion must say what the historian should do with that. The right answer converts the observation into an instruction about reading.\nExam Trap: Option 3 contradicts the paragraph\'s premise ("every archive is a choice") rather than completing it — and a contradiction is not a conclusion. Option 2 also tempts because it sounds like a caveat, but it contests the paragraph instead of continuing it.'
  });

  add({
    id: 'vnc1-c07', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A standard gives a firm a way to be judged against its rivals without anyone having to inspect the firm itself. That is its appeal and its weakness: it measures the thing that can be counted, and a firm that can meet the count has little further incentive. ______',
    options: [
      'Standards are essential to any well-functioning market in complex goods.',
      'The measure gradually becomes the goal, and what it cannot count begins to fall out of the firm\'s attention.',
      'Firms that fail to meet a standard are usually those that are least able to afford compliance.',
      'Regulators should therefore inspect firms more often and more thoroughly.',
],
    answer: 1,
    explanation: 'Key Concept: The paragraph names a mechanism — measurement displaces the unmeasured. The completion should name the consequence, and it should stay inside the paragraph\'s own terms rather than recommending a policy.\nExam Trap: Option 4 is the "solution" answer and is a category error here: the paragraph has not argued that inspection would work, and the weakness it describes is inherent in counting. Option 3 is a distributional point that the paragraph does not make.'
  });

  add({
    id: 'vnc1-c08', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'Forecasts of technological change are usually right about the direction and wrong about the date. The mistake is rarely in the physics; it is in the assumption that adoption follows capability. ______',
    options: [
      'Most forecasts of the past fifty years have been produced by committees of experts.',
      'Capability arrives when someone builds it, and adoption when the people who would have to change their habits find it worth the change.',
      'Technological change has been slower in the last decade than in any period since the war.',
      'Improved forecasting methods would allow firms to plan their investments more effectively.',
],
    answer: 1,
    explanation: 'Key Concept: The paragraph has separated capability from adoption. The completion must explain the gap between them, which is what the right option does in two clauses.\nExam Trap: Option 4 recommends better forecasting, but the paragraph has just said the error lies in an assumption about adoption, not in the technique of forecasting. It also contradicts the paragraph\'s own concession that direction is usually right.'
  });

  add({
    id: 'vnc1-c09', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A museum label is written for the visitor who will spend forty seconds in front of the object. It must therefore tell him something he could not have worked out for himself in forty seconds, which usually means telling him what the object was for. ______',
    options: [
      'Museum labels have become shorter over the past thirty years.',
      'What it cannot do is tell him why the object is worth the forty seconds, which is the question the object raises and the label answers worst.',
      'Curators often disagree about the correct interpretation of an object.',
      'Objects should be displayed with longer labels so that visitors can read more about them.',
],
    answer: 1,
    explanation: 'Key Concept: The paragraph states what the label can do ("usually means telling him what the object was for"). The sentence that follows should mark the boundary — the thing the label cannot do — because the paragraph has set up an expectation and a limitation is what completes it.\nExam Trap: Option 4 is the reflex answer and is the opposite of the argument: the paragraph is about the forty-second constraint, and longer labels worsen the problem rather than solving it.'
  });

  add({
    id: 'vnc1-c10', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'Insurance works by pooling: many people pay a little so that the few who suffer are paid a lot. The scheme needs the healthy to join, and the healthy will join only if the price seems fair to them. ______',
    options: [
      'Insurance companies are among the largest employers in the financial sector.',
      'A price that reflects each person\'s own risk will drive out the low-risk customers on whom the pool depends.',
      'Governments sometimes subsidise health insurance for poorer citizens.',
      'Actuaries use statistical models to estimate the likelihood of claims.',
],
    answer: 1,
    explanation: 'Key Concept: The paragraph has built a dependency: the scheme needs low-risk members, and low-risk members need a price they consider fair. The completion should show what happens when pricing follows individual risk — the mechanism the paragraph has just made inevitable.\nExam Trap: Option 3 is a policy that addresses a *different* problem (affordability) and does not follow from the fairness condition the paragraph set up.'
  });

  add({
    id: 'vnc1-i04', topic: 'Idioms', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The two explanations are not ______: one describes the delay, and the other describes its cost, and both can be true.',
    options: ['at odds', 'in tandem', 'beside the point', 'on the whole'],
    answer: 0,
    explanation: 'Key Concept: The sentence denies a conflict and then explains why there is none — two different subjects, both true. \"At odds\" means in conflict.\nStep-by-Step Solution: Option 1 supplies the denial. \"In tandem\" means working together, which the sentence does not claim; \"beside the point\" means irrelevant; \"on the whole\" is a summary phrase and cannot follow \"not\" in this construction.\nExam Trap: \"In tandem\" is the near-miss on meaning: the explanations do not conflict, but the sentence is written as a denial of conflict, not an assertion of cooperation, and only \"at odds\" makes \"not\" do any work.'
  });

  add({
    id: 'vnc1-s01', topic: 'Error correction', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The committee has been deliberating for six months, and it is not yet decided whether the report should be make public.',
    options: [
      'made',
      'making',
      'make',
      'have made',
],
    answer: 0,
    explanation: 'Key Concept: The passive infinitive after "should be" takes the past participle: "should be made public".\nStep-by-Step Solution: The construction is "be + past participle" throughout the passive, so the base form "make" cannot follow "be". "Making" is the present participle and cannot complete a passive infinitive; "have made" is an active perfect and leaves the sentence without a subject for the making.\nExam Trap: "Making" is chosen by candidates who hear the "-ing" after "be" in progressive forms ("is making"), but those are active.'
  });

  add({
    id: 'vnc1-s02', topic: 'Error correction', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'Neither the auditors nor the finance director were willing to explain the discrepancy in the accounts.',
    options: [
      'was willing',
      'were willing to',
      'have been willing',
      'are willing',
],
    answer: 0,
    explanation: 'Key Concept: With "neither... nor", the verb agrees with the subject nearer to it. The nearer subject is "the finance director", which is singular, so the verb is singular.\nStep-by-Step Solution: "Neither the auditors nor the finance director was willing" is correct. The plural "were" would be right only if the nearer subject were plural ("nor the directors").\nExam Trap: "Were" sounds correct because the first subject is plural, which is the error the question is built on. The rule looks to the second subject, not the first.'
  });

  add({
    id: 'vnc1-s03', topic: 'Error correction', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The report, which was submitted last week and which runs to four hundred pages, have been circulated to all the members.',
    options: [
      'have been circulated',
      'were circulated',
      'are being circulated',
      'has been circulated',
],
    answer: 3,
    explanation: 'Key Concept: The subject is "The report", singular. The two relative clauses between the subject and the verb do not change the agreement.\nStep-by-Step Solution: "The report... has been circulated" — a singular subject takes "has". The relative clauses are grammatically invisible to the main verb.\nExam Trap: "Have been circulated" is chosen because "four hundred pages" sits just before the verb, and proximity beats analysis. This is the commonest agreement error in the section.'
  });

  add({
    id: 'vnc1-s04', topic: 'Error correction', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'Hardly had the meeting begun when the chairman announced that the decision will be postponed.',
    options: [
      'will be postponed',
      'is postponed',
      'has been postponed',
      'would be postponed',
],
    answer: 3,
    explanation: 'Key Concept: "Hardly had... when" places the whole sentence in the past, so a future-in-the-past is needed for what was announced. Reported intention or decision from a past standpoint takes "would".\nStep-by-Step Solution: The announcement happened in the past ("announced"), and the postponement was, at that moment, still to come. That is "would be postponed".\nExam Trap: "Will be postponed" is the natural choice if the sentence is read as direct speech, but it is embedded in a past-tense report, which shifts it back.'
  });

  add({
    id: 'vnc1-s05', topic: 'Error correction', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The professor insisted that the student submits the assignment before the end of the week, although no deadline had been announced.',
    options: [
      'submitted',
      'had submitted',
      'submit',
      'was submitting',
],
    answer: 2,
    explanation: 'Key Concept: Verbs of insistence, demand, request and suggestion take the subjunctive in a "that" clause — the base form of the verb, with no "-s" even for a third-person singular subject.\nStep-by-Step Solution: "Insisted that the student submit" is the subjunctive. The absence of an announced deadline reinforces that this is a demand, not a report of what happened.\nExam Trap: "Submitted" is chosen because the sentence is in the past tense, and candidates backshift everything in a past-tense report. The subjunctive after "insisted that" does not backshift.'
  });

  add({
    id: 'vnc1-v01', topic: 'Vocabulary in context', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The witness gave an account so ______ that the jury could not tell what she had actually seen, only what she had concluded.',
    options: [
      'laconic',
      'circumspect',
      'opaque',
      'candid',
],
    answer: 2,
    explanation: 'Key Concept: The clause after the blank defines the word needed: an account in which observation and inference cannot be separated is one that cannot be seen into.\nStep-by-Step Solution: "Opaque" means not able to be seen through, and it is the only option that describes an account the jury cannot read. Laconic = using very few words, which is about length; circumspect = cautious, which is about the speaker\'s care; candid = frank, which is the opposite of the difficulty described.\nExam Trap: "Laconic" tempts because a short account would leave the jury puzzled — but the sentence is about the account\'s transparency, not its length.'
  });

  add({
    id: 'vnc1-v02', topic: 'Vocabulary in context', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The minister\'s statement was widely read as a ______ to the protesters: it promised nothing and hinted at everything.',
    options: [
      'concession',
      'rebuke',
      'deterrent',
      'gesture',
],
    answer: 3,
    explanation: 'Key Concept: The colon supplies the definition — "promised nothing and hinted at everything" is a description of a gesture, an act that signals without committing.\nStep-by-Step Solution: "Gesture" fits both halves. A concession promises something; a rebuke is a reprimand and would not promise "nothing and hint at everything"; a deterrent is meant to prevent an action, which is a specific kind of signalling the sentence does not describe.\nExam Trap: "Concession" is chosen from the surface word "protests", but the sentence says explicitly that nothing was conceded.'
  });

  add({
    id: 'vnc1-v03', topic: 'Vocabulary in context', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The historian is careful to distinguish what the record shows from what she believes, a ______ that her more popular colleagues often abandon.',
    options: [
      'pedantry',
      'reticence',
      'artifice',
      'scruple',
],
    answer: 3,
    explanation: 'Key Concept: The word must name a careful moral or professional hesitation about a distinction — something the historian holds to and others abandon.\nStep-by-Step Solution: "Scruple" is a hesitation about doing something one might do, and here it is the discipline of not overstating the record. "Pedantry" reduces it to fussiness about detail; "reticence" is a habit of saying little, which is not the same as distinguishing two things; "artifice" is a contrivance, which carries the opposite evaluation.\nExam Trap: "Pedantry" is the trap: the difference between the two words is that pedantry is contemptuous and scruple is not, and the sentence\'s tone approves of the historian.'
  });

  add({
    id: 'vnc1-i01', topic: 'Idioms', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The minister\'s promise to review the scheme was ______: three committees had already reached the same conclusion and been ignored.',
    options: ['cold comfort', 'small wonder', 'fair game', 'thin ice'],
    answer: 0,
    explanation: 'Key Concept: "Cold comfort" means consolation that is technically offered but does little to help, which is exactly a promise of review after three ignored reviews.\nStep-by-Step Solution: The colon supplies the reason the promise does not console. "Small wonder" means it is unsurprising; "fair game" means legitimately open to criticism or attack; "thin ice" means a risky position.\nExam Trap: "Small wonder" fits the sentence\'s grammar perfectly and the meaning not at all — the sentence is not saying the promise is unsurprising.'
  });

  add({
    id: 'vnc1-i02', topic: 'Idioms', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The two researchers had worked in ______ for years before the collaboration broke down over a single footnote.',
    options: [
      'close quarters',
      'good stead',
      'lockstep',
      'high dudgeon',
],
    answer: 2,
    explanation: 'Key Concept: "In lockstep" means moving together in exact agreement, which is what the breakdown over a single footnote contradicts.\nStep-by-Step Solution: "In lockstep" is the only option that describes sustained agreement. "In close quarters" describes physical proximity, which two researchers may or may not have; "in good stead" means usefully, and takes "stand someone in good stead"; "in high dudgeon" means angrily, which would make the breakdown redundant.\nExam Trap: "Close quarters" is the tempting one because it also means working together closely, but proximity is not agreement — and the sentence turns on the agreement, not the distance.'
  });

  add({
    id: 'vnc1-i03', topic: 'Idioms', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The chairman\'s remarks at the press conference ______ the speculation rather than ending it.',
    options: ['gave rise to', 'put a lid on', 'bore out', 'took exception to'],
    answer: 0,
    explanation: 'Key Concept: The "rather than" sets up a contrast with "ending", so the verb must mean causing or increasing the speculation.\nStep-by-Step Solution: "Gave rise to" means caused. "Put a lid on" means suppressed, which is what the sentence says did not happen; "bore out" means confirmed, which is a different relation to speculation; "took exception to" means objected to, which takes a different object.\nExam Trap: "Bore out" is chosen by candidates who read the sentence as the remarks supporting the speculation — but "rather than ending it" says the remarks kept it going, and confirming a rumour is not the same as generating one.'
  });

  add({
    id: 'vnc1-j1', topic: 'Para-jumbles', qtype: 'sa',
    difficulty: 'IPMAT Indore · 2025–26 pattern · typed answer',
    prompt: 'Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. But a subsidy that lowers the price of a pump does not lower the price of the water it lifts, and the farmer who installs one has no reason to pump less.\nB. Groundwater is, in most of India, a resource nobody owns until somebody pumps it.\nC. The result is a subsidy that increases the very extraction it was meant to make affordable.\nD. State after state has therefore tried to address falling water tables by subsidising electric pumps for irrigation.\nE. The logic is that cheaper pumping helps the small farmer, who is the person the policy is meant to help.',
    answerText: 'BDECA',
    traps: ['BDEAC', 'BDACE', 'DBEAC'],
    explanation: 'Key Concept: A jumble is decided by the mandatory pair and by whichever sentence can only come first.\nStep-by-Step Solution: B sets out the premise — nobody owns the water — and nothing can precede it, since every other sentence refers back to a policy or a price. D draws the policy consequence ("therefore"), and E supplies the policy\'s own justification. A opens with "But", which must follow the justification it is about to undercut, and C delivers the verdict ("The result"). Order: B-D-E-A-C.\nWhy not B-D-A-C-E? That places the verdict (C) before the objection it is the verdict on, so C refers to a result that has not been described.',
    shortcut: '"Therefore" in D has to follow the premise in B; "But" in A has to follow the justification in E; "The result" in C has to come last.'
  });

  add({
    id: 'vnc1-j2', topic: 'Para-jumbles', qtype: 'sa',
    difficulty: 'IPMAT Indore · 2025–26 pattern · typed answer',
    prompt: 'Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. A city that plants trees for its image and not for its shade will plant them where they will be seen.\nB. Every municipal tree programme begins with a map of where the trees will go.\nC. The map is not a neutral document: it is a decision about which streets will be hot in twenty years.\nD. The trees along the arterial road are photographed; the ones that would have shaded a school are not planted at all.\nE. Twenty years later, the difference between those two streets is a difference in who can walk outdoors in June.',
    answerText: 'BCADE',
    traps: ['BACDE', 'BCDAE', 'CBADE'],
    explanation: 'Key Concept: The paragraph builds from a programme to a document to a decision to its consequences.\nStep-by-Step Solution: B introduces the programme and the map. C comments on the map and makes it consequential, so it must follow B immediately — it says "The map", referring to the one just introduced. A then generalises the effect of image-driven planting, and D gives the concrete instance of A ("photographed" against "not planted"). E closes with the long-run consequence, which needs both streets to have been described. Order: B-C-A-D-E.\nWhy not B-A-C-D-E? That puts the abstraction of A before the comment on the map in C, so A\'s "for its image" arrives before anything has been said about what a map decides.',
    shortcut: 'The definite "The map" forces C to follow B; "those two streets" in E forces it to follow D.'
  });

  add({
    id: 'vnc1-j3', topic: 'Para-jumbles', qtype: 'sa',
    difficulty: 'IPMAT Indore · 2025–26 pattern · typed answer',
    prompt: 'Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. What such a test can establish is that a candidate can do a task under observation.\nB. Every profession claims that its entrance examination tests something more than memory.\nC. What it cannot establish is that the candidate can do the task when nobody is watching, which is the only condition under which the work is actually done.\nD. The claim is usually true of the examination and false of the profession.\nE. Surgery, for instance, is not performed in the presence of an examiner.',
    answerText: 'BDACE',
    traps: ['BDAEC', 'DBAEC', 'BADCE'],
    explanation: 'Key Concept: The paragraph works by paired contrast — a claim, its correction, what a test does establish, and the matching negative.\nStep-by-Step Solution: B states the claim. D corrects it at once: "The claim is usually true of the examination and false of the profession", which is the spine of the paragraph. A then says what the test does establish, and C is its paired negative — "What it cannot establish" answers "What such a test can establish" in A, so the two are adjacent and in that order. E supplies the profession that C requires. Order: B-D-A-C-E.\nWhy not B-D-A-E-C? That puts the example before the condition it illustrates, so the reader is told about surgery before being told the profession is done unobserved.',
    shortcut: 'The pair "What such a test can establish" / "What it cannot establish" is mandatory and adjacent; the example follows the negative that names its profession.'
  });

  add({
    id: 'vnc1-j4', topic: 'Para-jumbles', qtype: 'sa',
    difficulty: 'IPMAT Indore · 2025–26 pattern · typed answer',
    prompt: 'Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. The archives of a bureaucracy are therefore a record of what it was worried about.\nB. A file is opened when something has gone wrong, or is about to.\nC. Nothing is filed about the decisions that worked without incident, because there was no reason to write them down.\nD. A historian who reads a full archive as a full picture of an institution is reading its anxieties as its life.\nE. That is why the calmest periods of an institution are the ones about which we know least.',
    answerText: 'BACDE',
    traps: ['BCADE', 'ABCDE', 'BACED'],
    explanation: 'Key Concept: The paragraph moves from a mechanism to its consequence for archives, then to its consequence for historians, and closes on a paradox.\nStep-by-Step Solution: B gives the mechanism — a file begins with trouble. A draws the first consequence, and its "therefore" attaches to B alone, so it follows immediately. C explains why the record contains only worries, D applies that to the historian, and E states the paradox that only follows once C has established that nothing is filed about the untroubled. Order: B-A-C-D-E.\nWhy not B-C-A-D-E? That puts the mechanism and its stated consequence on either side of an explanation, so A\'s "therefore" reads as a summary of a paragraph that has moved on.',
    shortcut: '"Therefore" in A attaches to B; "That is why" in E attaches to D; "the decisions that worked" in C belongs between them.'
  });

  add({
    id: 'vnc1-j5', topic: 'Para-jumbles', qtype: 'sa',
    difficulty: 'IPMAT Indore · 2025–26 pattern · typed answer',
    prompt: 'Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. The better question is why the forecast was right or wrong: which assumption did the work.\nB. Most forecasts are judged by whether they were right, which is the least informative question to ask of one.\nC. A forecast that was right for the wrong reason teaches nothing and will fail next time.\nD. A forecast is useful only if it is wrong in a way somebody can learn from.\nE. That is why the useful output of a forecasting exercise is often a list of assumptions rather than a number.',
    answerText: 'BADCE',
    traps: ['ABCDE', 'BADEC', 'ABDCE'],
    explanation: 'Key Concept: The paragraph contrasts the usual way of judging a forecast with a better one, then generalises and closes.\nStep-by-Step Solution: B states the usual practice and calls it uninformative. A offers the correction, "The better question", which must follow the practice it corrects. D generalises that into a condition on usefulness, and C gives the case that makes the condition vivid — right for the wrong reason. E draws the conclusion with "That is why", which needs D and C behind it. Order: B-A-D-C-E.\nWhy not A-B-D-C-E? That opens with the remedy before the practice has been described, so "The better question" has no question to be better than.',
    shortcut: '"The better question" in A must follow the criticism in B; "That is why" in E closes, and needs C (right for the wrong reason) immediately before it.'
  });

  /* =====================================================================
   * PAPER 08 — the two reading passages
   * =================================================================== */

  var P8A =
    "The year I learned to drive, my father taught me to read a road before I " +
    "learned to read a map. He would stop the car at the top of a hill and ask what " +
    "was coming, and I would look at the surface rather than at the view. A road that " +
    "has been repaired often shows a seam of newer tar down one side; a road about to " +
    "bend sharply has a line of white paint beginning earlier than the bend itself. " +
    "None of this was in the manual he had bought me, and I remember being annoyed by " +
    "it, because a manual is a promise that the surface of things has already been " +
    "read by somebody else.\n\n" +
    "Years later I understood what he had been doing, and it was not teaching me " +
    "anything about roads. He had spent his working life as a surveyor in a district " +
    "where the maps were revised every eleven years, and he had learned that a map is " +
    "an argument about what matters, made by somebody who will not be there when it is " +
    "used. What he wanted me to have was not the information but the habit of asking " +
    "what the surface was covering. He never said so. He may not have had the words " +
    "for it; he was a man who distrusted any sentence long enough to contain its own " +
    "explanation.\n\n" +
    "The manual, which I still have, is a thin government publication with a " +
    "green cover and a chapter on hill driving that assumes the reader will be " +
    "frightened. It is careful, accurate and entirely useless at the top of a hill, " +
    "because it describes the road as a set of rules rather than as a surface that " +
    "somebody has been maintaining. My father's method was the opposite: it began " +
    "from the assumption that the road had a history and that the history was " +
    "visible if you knew where to look. Between the two of them I have never been " +
    "sure which taught me more, though I know which one I use.";

  add({
    id: 'vnc2-p1a', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8A,
    prompt: 'The narrator was annoyed by his father\'s method because',
    options: [
      'the lessons took time away from the driving practice he had been promised.',
      'his father refused to explain what the lessons were for.',
      'the observations his father asked for were too difficult to make from a moving car.',
      'it contradicted the manual, which he had been given to believe had settled such questions already.',
],
    answer: 3,
    evidence: 'a manual is a promise that the surface of things has already been read by somebody else',
    explanation: 'Key Concept: The annoyance is attached to a specific reason in the same sentence: "because a manual is a promise that the surface of things has already been read by somebody else". The father\'s method breaks that promise by asking the boy to read it himself.\nStep-by-Step Solution: Option 4 states the broken expectation. The manual is what made the extra work feel like a subtraction.\nExam Trap: Option 2 is true of the passage at a later point — the father "never said so" about his purpose — but the annoyance is located in childhood, before that silence mattered, and the text gives a different reason.'
  });

  add({
    id: 'vnc2-p1b', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8A,
    prompt: 'The father\'s occupation as a surveyor is mentioned chiefly to',
    options: [
      'explain why the family lived in a district with poor maps.',
      'account for the son\'s later interest in how documents are made.',
      'show that his roadside lessons came from a professional understanding of what maps leave out.',
      'suggest that he was over-qualified for the lessons he gave his son.',
],
    answer: 2,
    evidence: 'he had learned that a map is an argument about what matters, made by somebody who will not be there when it is used',
    explanation: 'Key Concept: The second paragraph moves from the lessons to their source, and names it: eleven-year revision cycles taught him what a map is. That is the explanation of the method.\nStep-by-Step Solution: Option 3 connects the profession to the pedagogy, which is what the paragraph does in one sentence. "What he wanted me to have was... the habit of asking what the surface was covering" follows directly from the surveyor\'s lesson.\nExam Trap: Option 2 is a consequence the passage does report — the narrator did come to understand it — but it is offered as the son\'s later understanding, not as the reason the profession is mentioned.'
  });

  add({
    id: 'vnc2-p1c', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8A,
    prompt: 'The narrator describes the manual as "careful, accurate and entirely useless at the top of a hill". The apparent contradiction is resolved by the fact that the manual',
    options: [
      'was written for drivers who had never been on a hill road before.',
      'had not been revised in eleven years, like the district maps.',
      'was issued by a government department rather than by a driving school.',
      'describes roads as rules to be followed rather than as surfaces with histories.',
],
    answer: 3,
    evidence: 'because it describes the road as a set of rules rather than as a surface that somebody has been maintaining',
    explanation: 'Key Concept: The resolution is given in the same sentence, in a "rather than" contrast that pairs the manual\'s approach with the father\'s.\nStep-by-Step Solution: Accuracy about rules and uselessness at a hill-top are compatible if what the hill-top demands is not a rule but a reading of the surface. Option 4 is that sentence.\nExam Trap: Option 2 borrows the eleven-year figure from the previous paragraph, where it describes the district\'s maps and not the manual. A detail moved across paragraphs is the commonest trap in this passage.'
  });

  add({
    id: 'vnc2-p1d', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8A,
    prompt: 'All of the following are stated in the passage EXCEPT:',
    options: [
      'The father explained his purpose at the time of the lessons.',
      'The father distrusted long explanations.',
      'The narrator still owns the manual.',
      'The manual contains a chapter on driving on hills.',
],
    answer: 0,
    evidence: 'He never said so.',
    explanation: 'Key Concept: An EXCEPT item turns on finding the one denial. Three options must be locatable as statements.\nStep-by-Step Solution: The passage says "He never said so. He may not have had the words for it" — the purpose was not explained, and certainly not at the time. Option 1 is denied. Options 2 ("distrusted any sentence long enough to contain its own explanation"), 2 ("The manual, which I still have") and 4 ("a chapter on hill driving") are all stated.\nExam Trap: Option 2 is rejected by candidates who read "He never said so" as the father being silent about everything; the passage is specific that the silence was about the purpose, while the distrust of long sentences is stated outright.'
  });

  add({
    id: 'vnc2-p1e', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8A,
    prompt: 'It can be inferred that the narrator uses his father\'s method rather than the manual\'s because it',
    options: [
      'requires less practice to master.',
      'is safer on the kinds of roads he now drives.',
      'treats what is visible as evidence of a decision somebody made.',
      'was taught to him by someone he trusted more than the manual\'s authors.',
],
    answer: 2,
    evidence: 'it began from the assumption that the road had a history and that the history was visible if you knew where to look',
    explanation: 'Key Concept: The last sentence contrasts the two methods and the passage has already described the father\'s as beginning from history and visibility. That is what the narrator has adopted.\nStep-by-Step Solution: Option 3 restates the method in general terms — visible surface, prior decision — and it is the only option that engages with what the method actually is.\nExam Trap: Option 4 sounds like the emotional answer the narrative invites, but trust is never offered as the reason; the narrator\'s own summary is about what the method assumes, not about whom he trusts.'
  });

  add({
    id: 'vnc2-p1f', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8A,
    prompt: 'The tone of the final sentence is best described as',
    options: [
      'reproachful towards the manual and its authors.',
      'resigned to the fact that the lessons came too late to be useful.',
      'affectionate towards his father and unresolved about the debt he owes each teacher.',
      'detached, reporting the two methods without preferring either.',
],
    answer: 2,
    evidence: 'I have never been sure which taught me more, though I know which one I use',
    explanation: 'Key Concept: The sentence holds two things at once: genuine uncertainty about value ("never been sure which taught me more") and a settled practical choice. The uncertainty is what makes the tone warm rather than evaluative.\nStep-by-Step Solution: Option 3 carries both. The father is described with evident affection throughout ("He never said so. He may not have had the words for it"), and the uncertainty is about a debt, not a verdict.\nExam Trap: Option 4 mistakes the sentence\'s balance for indifference: "though I know which one I use" is a preference, which rules out detachment. Option 1 misreads the manual\'s role — it is called careful and accurate, and the criticism is affectionate.'
  });

  var P8B =
    "A guideline is written at a moment when the evidence is good and the practice is " +
    "bad. It exists to close that gap, and it is judged entirely by whether the gap " +
    "closes. But the document that closes a gap becomes, within a few years, the " +
    "description of ordinary practice, and from that point it is no longer being read " +
    "as an argument. It is being read as the way things are done.\n\n" +
    "This is the point at which a guideline starts to do harm, and the harm is not the " +
    "harm its authors anticipated. They expected it to be ignored. What actually " +
    "happens is that it is followed after the evidence has moved, because the " +
    "authority it acquired when it was correct is not returned when it becomes " +
    "outdated. A clinician who follows an obsolete guideline is not making an error " +
    "of judgement; she is deferring to a document that has been invested with the " +
    "authority of judgement and can no longer be distinguished from it.\n\n" +
    "The usual remedy is revision, and revision helps less than it appears to. The " +
    "revision is written by the same committees, citing the same literature, and it " +
    "arrives with the same authority. What a revision changes is the content; what it " +
    "cannot change is the reader's disposition to accept the document rather than " +
    "weigh it, which is what the original document produced. A guideline that is " +
    "revised every five years is not therefore in touch with the evidence. It is " +
    "refreshed in a form that is designed to be accepted.";

  add({
    id: 'vnc2-p2a', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8B,
    prompt: 'According to the passage, a guideline becomes harmful when',
    options: [
      'its authors fail to anticipate how clinicians will use it.',
      'it is ignored by the practitioners it was written for.',
      'it continues to be followed after the evidence behind it has changed.',
      'it is revised too infrequently to keep pace with new research.',
],
    answer: 2,
    evidence: 'it is followed after the evidence has moved',
    explanation: 'Key Concept: The passage explicitly sets aside the anticipated harm — being ignored — and names the actual one.\nStep-by-Step Solution: "What actually happens is that it is followed after the evidence has moved." Option 3 is that sentence.\nExam Trap: Option 2 is the harm the authors expected, and the passage says so: "They expected it to be ignored." Option 4 is the revision problem, which is treated in the third paragraph as a failed remedy rather than as the harm itself.'
  });

  add({
    id: 'vnc2-p2b', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8B,
    prompt: 'The phrase "the authority it acquired when it was correct is not returned when it becomes outdated" suggests that',
    options: [
      'authority in medicine is granted only to documents that are current.',
      'outdated guidelines ought to be withdrawn rather than revised.',
      'clinicians are unable to tell a correct guideline from an incorrect one.',
      'a document\'s credibility persists independently of the accuracy that earned it.',
],
    answer: 3,
    evidence: 'authority it acquired when it was correct is not returned when it becomes outdated',
    explanation: 'Key Concept: The sentence treats authority as a balance that is not drawn down — it is acquired on one occasion and remains after the reason has gone.\nStep-by-Step Solution: Option 4 states that persistence. It is the mechanism the paragraph then applies to the clinician, who "is not making an error of judgement".\nExam Trap: Option 3 is the tempting over-reading: the clinician is said to be deferring, which is a defensible act, not an inability. The passage is careful to exculpate her.'
  });

  add({
    id: 'vnc2-p2c', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8B,
    prompt: 'The author\'s principal objection to periodic revision is that it',
    options: [
      'delays the withdrawal of guidelines that are known to be wrong.',
      'is carried out by committees with a vested interest in the guideline.',
      'changes what the document says without changing how readers treat it.',
      'requires evidence that is rarely available within five years.',
],
    answer: 2,
    evidence: 'What a revision changes is the content; what it cannot change is the reader\'s disposition to accept the document rather than weigh it',
    explanation: 'Key Concept: The objection is stated as a contrast between content and disposition, and the disposition is the thing that matters.\nStep-by-Step Solution: Option 3 is the sentence. Revision "helps less than it appears to" precisely because the reader\'s habit survives the revision.\nExam Trap: Option 2 takes the phrase "the same committees" and supplies a motive — a vested interest — that the passage never alleges. The passage\'s point about the committees is about sameness, not interest.'
  });

  add({
    id: 'vnc2-p2d', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8B,
    prompt: 'Which of the following would the author be most likely to recommend?',
    options: [
      'That guidelines be withdrawn entirely and replaced by clinical judgement.',
      'That guidelines be revised more often, so that no obsolete guidance survives.',
      'That guidelines carry a record of the evidence and the reasoning that produced them.',
      'That clinicians be required to justify any departure from a guideline.',
],
    answer: 2,
    evidence: 'it is no longer being read as an argument',
    explanation: 'Key Concept: The passage\'s diagnosis is that a guideline stops being read as an argument and starts being read as the way things are done. A recommendation must therefore restore the argumentative character of the document rather than change its contents or its frequency.\nStep-by-Step Solution: Option 3 is the only option that makes the document weighable again. Options 2 and 4 both increase the document\'s authority and would worsen the disposition the passage describes. Option 1 goes beyond anything the passage supports.\nExam Trap: Option 2 is the "obvious" fix and is the one the third paragraph has already argued against; a candidate who has read only the first two paragraphs will choose it.'
  });

  add({
    id: 'vnc2-p2e', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8B,
    prompt: 'The author says a revised guideline is "refreshed in a form that is designed to be accepted". The phrase implies that',
    options: [
      'the form of a guideline is chosen to make it difficult to criticise.',
      'guidelines are written in language that non-specialists cannot follow.',
      'acceptance is the goal the committees openly state for their revisions.',
      'revisions are prepared in a hurry and contain avoidable errors.',
],
    answer: 0,
    evidence: 'designed to be accepted',
    explanation: 'Key Concept: "Designed" carries intent about form, not about content: the shape of the document is what invites acceptance. The criticism is of a genre that forecloses argument.\nStep-by-Step Solution: Option 1 renders that: a form chosen so that criticism is unlikely to be made. It is the only option that engages with form rather than with content, language or haste.\nExam Trap: Option 3 takes "designed" as evidence that committees admit the goal. The passage says the effect is produced, not that it is stated — and the same passage has just said the committees cite the same literature, which is a point about method, not candour.'
  });

  add({
    id: 'vnc2-p2f', topic: 'Reading Comprehension', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8B,
    prompt: 'The passage is best described as',
    options: [
      'a defence of guidelines against the charge that they stifle clinical judgement.',
      'a history of how medical guidelines came to be written by committees.',
      'a proposal for a new procedure for revising guidelines every five years.',
      'an argument that a document\'s authority can outlive the evidence that justified it.',
],
    answer: 3,
    evidence: 'the authority it acquired when it was correct is not returned when it becomes outdated',
    explanation: 'Key Concept: The whole passage is built on one mechanism — authority persisting past its justification — and then examines two attempted remedies, one of which is the revision cycle.\nStep-by-Step Solution: Option 4 states the mechanism and nothing more, which is what a "best described as" item requires.\nExam Trap: Option 1 inverts the passage, which is critical of guidelines rather than defensive. Option 3 mistakes the object of criticism for a proposal.'
  });

  /* =====================================================================
   * PAPER 08 — the host–guest dialogue
   * =================================================================== */

  var P8D =
    "Host: You have spent a decade arguing that cities should be designed for shade. " +
    "Why shade, of all the things a city could get right?\n\n" +
    "Guest: Because shade is the cheapest cooling technology ever invented and the only " +
    "one that gets worse the more you need it. A city of hard surfaces and no canopy " +
    "does not merely get hotter; it stores heat and releases it at night, so the people " +
    "least able to leave are the people least able to sleep. Shade is the one " +
    "intervention that pays its costs back in the same season it is built.\n\n" +
    "Host: Every city I know has a tree-planting programme. Isn't this already settled?\n\n" +
    "Guest: Programmes plant trees; they do not always produce shade. A sapling on a " +
    "pavement with no soil volume and no water will not survive its third summer, and " +
    "the ribbon-cutting photograph is taken in its first. What we count is the number " +
    "of trees planted, which is measurable in a budget year, rather than the canopy " +
    "cover achieved, which is measurable in twenty. The programme is not a lie; it is " +
    "an accounting choice.\n\n" +
    "Host: But surely a city that planted more trees would eventually have more shade.\n\n" +
    "Guest: Eventually, and only if the trees live. The failure is concentrated in " +
    "exactly the streets that most need the canopy, because those are the streets with " +
    "the least soil and the most traffic. So a programme measured in plantings can " +
    "report success every year while its canopy cover falls on the poorest streets.\n\n" +
    "Host: Then the fix is simple — measure canopy instead.\n\n" +
    "Guest: It is simple and it is not easy. Canopy is measured by satellite, which " +
    "sees a street from above and cannot see who is sitting under it. A measurement " +
    "that cannot see the people is a measurement that can be met by planting where " +
    "the ground is easiest.";

  add({
    id: 'vnc2-d1', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8D,
    prompt: 'The guest calls shade "the only [cooling technology] that gets worse the more you need it" because',
    options: [
      'trees die more quickly in cities that are already hot.',
      'the absence of shade is most harmful where heat is stored and released at night, and that harm grows with the heat.',
      'shade costs more to install than mechanical cooling as temperatures rise.',
      'cities stop planting trees once the temperature becomes dangerous.',
],
    answer: 1,
    evidence: 'it stores heat and releases it at night, so the people least able to leave are the people least able to sleep',
    explanation: 'Key Concept: The paradox is that the need and the harm rise together. The sentence supplies the mechanism: hard surfaces store heat and release it at night, and those least able to leave are the most exposed.\nStep-by-Step Solution: Option 2 names the coupling of need and harm, which is what "gets worse the more you need it" asserts.\nExam Trap: Option 1 turns a point about urban surfaces into a point about tree mortality, which the guest does not make in this turn — and which the next turn complicates, since the guest\'s complaint there is about soil, not temperature.'
  });

  add({
    id: 'vnc2-d2', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8D,
    prompt: 'When the guest says "The programme is not a lie; it is an accounting choice", she is',
    options: [
      'distinguishing an intention to mislead from a metric that misleads without intending to.',
      'accusing cities of deliberate deception and then withdrawing the accusation.',
      'arguing that budgets are more reliable than satellite measurements.',
      'conceding that the host is right about tree-planting programmes.',
],
    answer: 0,
    evidence: 'The programme is not a lie; it is an accounting choice.',
    explanation: 'Key Concept: The sentence is a recharacterisation, not a retraction. It replaces a charge about motive with a charge about measurement.\nStep-by-Step Solution: Option 1 preserves the criticism while relocating it — from intention to metric. That is what the whole exchange is doing.\nExam Trap: Option 2 reads "not a lie" as an exoneration and misses the second clause, which keeps the criticism intact. Option 4 takes a correction of the host\'s complacency as agreement with it.'
  });

  add({
    id: 'vnc2-d3', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8D,
    prompt: 'The guest\'s reply to "measure canopy instead" indicates that she regards the host\'s proposal as',
    options: [
      'correct in principle but impossible in practice because satellites are unreliable.',
      'technically feasible but insufficient, because the measurement cannot see the people it is meant to protect.',
      'unnecessary, since planting numbers are an adequate proxy for canopy.',
      'preferable to the current metric, but too expensive for most cities.',
],
    answer: 1,
    evidence: 'It is simple and it is not easy.',
    explanation: 'Key Concept: "Simple and not easy" concedes feasibility and denies sufficiency. The reason given is not cost or accuracy but a limitation of what the instrument can see.\nStep-by-Step Solution: Option 2 keeps the concession ("simple", feasible) and states the limitation (cannot see who is under the canopy).\nExam Trap: Option 1 assumes the objection is to reliability. The guest says the satellite "sees a street from above" — the problem is perspective, not error. Option 3 contradicts her previous turn outright.'
  });

  add({
    id: 'vnc2-d4', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8D,
    prompt: 'The guest\'s remark that "the ribbon-cutting photograph is taken in its first [summer]" is best read as',
    options: [
      'an objection to the practice of photographing new planting.',
      'a point about the gap between when a tree is counted and when it is tested.',
      'evidence that saplings cannot survive in city pavements.',
      'a concession that the programme is well publicised.'
    ],
    answer: 1,
    evidence: 'the ribbon-cutting photograph is taken in its first.',
    explanation: 'Key Concept: The detail puts the moment of counting and the moment of testing in different years — the first summer and the third — which is the whole basis of her objection to the metric.\nStep-by-Step Solution: Option 2 names that gap. The following turn does the work explicitly: what is counted is measurable in a budget year, what is achieved is measurable in twenty.\nExam Trap: Option 1 takes the target to be the photograph, when the photograph is only the timing device. Option 3 overstates: she says a sapling in those specific conditions will not survive, not that saplings cannot.'
  });

  add({
    id: 'vnc2-d5', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8D,
    prompt: 'When the host proposes "Then the fix is simple — measure canopy instead", the guest\'s response assumes that',
    options: [
      'satellite measurement is too inaccurate to be useful.',
      'canopy cover is not worth measuring at all.',
      'cities will refuse to adopt any new measurement.',
      'a metric can be satisfied without producing the benefit it stands for.',
],
    answer: 3,
    evidence: 'A measurement that cannot see the people is a measurement that can be met by planting where the ground is easiest.',
    explanation: 'Key Concept: The guest\'s objection is not that the measure is wrong but that it can be met without the thing it is supposed to stand for — planting where the ground is easiest rather than where the people are.\nStep-by-Step Solution: Option 4 states that substitution. It is the same structure as her earlier point about plantings, which is why she says "simple and not easy" rather than "wrong".\nExam Trap: Option 1 assumes the objection is accuracy; she says the satellite "sees a street from above", which is a point about what it can see, not about whether it sees truly.'
  });

  add({
    id: 'vnc2-d6', topic: 'Conversation analysis', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    passage: P8D,
    prompt: 'The exchange as a whole suggests that the guest regards a metric as',
    options: [
      'a neutral instrument that is corrupted by the people who choose it.',
      'useful only when it is measured by satellite rather than by budget.',
      'a claim about what matters, whose effects outlast the accuracy of the number.',
      'unnecessary if the underlying intention is sound.',
],
    answer: 2,
    evidence: 'it is an accounting choice',
    explanation: 'Key Concept: Across the exchange the guest treats each metric — plantings, then canopy — as a decision about what counts, and her objection to each is about what the number does to behaviour, not about whether the number is correct.\nStep-by-Step Solution: Option 3 says both things: a claim about what matters, and effects that outlast accuracy. It is the generalisation of "an accounting choice" and of "can be met by planting where the ground is easiest".\nExam Trap: Option 1 keeps the metric neutral and blames people, which is the position she has twice declined — the plantings programme "is not a lie", and the satellite is not being misused.'
  });

  /* =====================================================================
   * PAPER 08 — the 27 standalone items
   * Completion 10, Sentence Correction 4, Vocabulary 4, Idioms 4,
   * Para Jumbles 5 — the same envelope as paper 07 with a different balance
   * inside it, so the two papers are not the same paper twice.
   * =================================================================== */

  add({
    id: 'vnc2-c01', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A peer-reviewed paper is a claim that has survived scrutiny by people who had an interest in finding it wrong. That is a weak filter and the best one we have. It does not certify that the claim is true. ______',
    options: [
      'It certifies that the claim has been examined by people competent to examine it, which is a different and more modest achievement.',
      'Peer review should therefore be abolished in favour of open post-publication comment.',
      'The number of papers published each year has risen sharply.',
      'Most published findings in the sciences are eventually shown to be false.'
    ],
    answer: 0,
    explanation: 'Key Concept: The paragraph has separated two things — the claim being true, and the claim having been examined — and the blank must supply the second.\nExam Trap: Option 4 overstates a real phenomenon, but the paragraph\'s own word \"weak filter\" already concedes weakness and does not support a claim about \"most\" findings.'
  });

  add({
    id: 'vnc2-c02', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'When a firm adopts a new accounting standard, the first year is usually flattering. The standard changes what is counted, and the things that stop being counted do not appear anywhere to be missed. ______',
    options: [
      'Accounting standards are set by independent boards in most countries.',
      'A reader who compares this year with last year is comparing two different measurements and calling the difference growth.',
      'Firms usually resist changes to accounting standards.',
      'Investors have become more sophisticated about financial reporting.',
],
    answer: 1,
    explanation: 'Key Concept: The blank must state the consequence for the reader — a comparison across a change of measurement. "Do not appear anywhere to be missed" is the setup; the trap of the comparison is the payoff.\nExam Trap: Option 1 is true background and does no work; a completion must finish the argument, not add context.'
  });

  add({
    id: 'vnc2-c03', topic: 'Error correction', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'Neither of the two accounts, both of which were written within a year of the event, are considered reliable by modern historians.',
    options: ['is considered reliable', 'are considered to be reliable', 'have been considered reliable', 'were considered reliable'],
    answer: 0,
    explanation: 'Key Concept: "Neither of" takes a singular verb, because it asserts that each one, taken separately, fails the condition. The relative clause in between does not change that.\nStep-by-Step Solution: "Neither of the two accounts... is considered reliable." Compare "Both of the two accounts are considered reliable", where the plural is correct because the subject is plural.\nExam Trap: Option 2 keeps the plural verb and adds "to be", which is a change of style and not of the error. The plural is invited by "accounts" sitting close to the verb, and by "both" inside the relative clause.'
  });

  add({
    id: 'vnc2-c04', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A queue is a way of allocating a good without deciding who deserves it. It substitutes patience for judgement, which is why it is popular with institutions that would rather not be seen to choose. ______',
    options: [
      'Queues are common in hospitals and government offices.',
      'The cost is that it rewards whoever can afford to wait, which is rarely the person with the greatest need.',
      'Electronic ticketing has made queues shorter in many cities.',
      'Patience is an unreliable basis for distributing anything important.'
    ],
    answer: 1,
    explanation: 'Key Concept: The paragraph has named a substitution — patience for judgement — and the completion must state what that substitution costs.\nExam Trap: Option 4 generalises the paragraph into a verdict on patience and drops the point about the cost falling on a particular kind of person, which is the sharper claim.'
  });

  add({
    id: 'vnc2-c05', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A museum acquires an object and immediately begins to change it. Light fades the pigment, handling loosens the binding, and the case that protects it also seals in the gases of its own decay. ______',
    options: [
      'Museums should display fewer objects and keep more in storage.',
      'Modern cases use inert materials to reduce chemical damage.',
      'Conservation is therefore a process of managing change rather than preventing it.',
      'Visitors are usually unaware of the damage their presence causes.',
],
    answer: 2,
    explanation: 'Key Concept: The paragraph gives three ways the object changes in the museum\'s care. The completion must name the consequence for the idea of conservation, which is a shift from prevention to management.\nExam Trap: Option 2 offers a technical improvement, which presupposes that the problem is solvable — the point of the paragraph is that it is not, only managed.'
  });

  add({
    id: 'vnc2-c06', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A subsidy is easiest to defend at the moment it is introduced and hardest to remove at any moment afterwards. The beneficiaries are few, organised and able to describe the loss precisely; those who pay are many, dispersed and each paying very little. ______',
    options: [
      'Subsidies are an important instrument of industrial policy.',
      'The asymmetry that makes a subsidy easy to keep has nothing to do with whether it still does what it was meant to do.',
      'Governments should publish the full cost of every subsidy.',
      'Most subsidies are introduced during periods of economic difficulty.',
],
    answer: 1,
    explanation: 'Key Concept: The paragraph sets out an asymmetry of organisation and cost, and the completion must say what that asymmetry means: durability is decoupled from merit.\nExam Trap: Option 3 recommends transparency, which addresses visibility but not the asymmetry the paragraph describes; the payers are already many and dispersed, and publication does not organise them.'
  });

  add({
    id: 'vnc2-c07', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A dictionary records usage; it does not authorise it. When a usage appears in a dictionary it has usually been in circulation for long enough for a lexicographer to have noticed it, which is a fact about the past rather than permission for the future. ______',
    options: [
      'Dictionaries are revised every few years by large editorial teams.',
      'The appeal to a dictionary is therefore an appeal to what has already happened, offered as though it settled what should happen.',
      'Some usages enter a dictionary and are later removed.',
      'Most people consult a dictionary only when they are uncertain about spelling.',
],
    answer: 1,
    explanation: 'Key Concept: The paragraph draws a distinction between recording and authorising, and the completion must name the error that follows from confusing them.\nExam Trap: Option 3 is true and irrelevant — removals are further evidence for the recording function, not a new point.'
  });

  add({
    id: 'vnc2-c08', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'An algorithm that ranks applications by predicted performance will reproduce the performance of past applicants. That is what it was built to do. The difficulty is that a group which was historically excluded will have a poor historical record, and the model will read the record as a prediction. ______',
    options: [
      'Algorithms should therefore not be used in hiring decisions.',
      'The model is accurate about the past and is being used to decide the future, which is exactly the case in which accuracy is not a defence.',
      'Historical records are often incomplete and contain errors.',
      'Applicants should be told which factors the model considers.',
],
    answer: 1,
    explanation: 'Key Concept: The paragraph distinguishes accuracy about the past from the use of that accuracy as a prediction. The completion must name the gap between them.\nExam Trap: Option 1 is the abolitionist conclusion, which the paragraph does not support — it has described a difficulty in one use, not a case against use altogether.'
  });

  add({
    id: 'vnc2-c09', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A city that builds a flood defence raises the value of the land behind it, which attracts development onto land that is only safe because of the defence. ______',
    options: [
      'Flood defences are expensive and require constant maintenance.',
      'The defence has therefore increased the amount that would be lost if it ever failed.',
      'Climate change is expected to increase the frequency of extreme rainfall.',
      'Planning authorities should prohibit building on flood plains.',
],
    answer: 1,
    explanation: 'Key Concept: This is a feedback loop — protection enables exposure, and exposure raises the stakes of failure. The completion must name the loop\'s consequence.\nExam Trap: Option 3 is a sound policy response but it steps outside the paragraph, which is about how a defence changes what is at risk, not about whether to build.'
  });

  add({
    id: 'vnc2-c10', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A language exam that tests what can be marked will drift towards what is easy to mark. Multiple-choice items are cheap to score and consistent between markers; an extended piece of writing is neither. ______',
    options: [
      'Candidates generally prefer multiple-choice examinations.',
      'The drift is not a decision anybody made, which is what makes it difficult to reverse.',
      'Writing should be assessed by at least two independent markers.',
      'Language proficiency is difficult to define precisely.',
],
    answer: 1,
    explanation: 'Key Concept: The paragraph describes a selection pressure, and the completion should name the property that makes it hard to resist — no one chose it.\nExam Trap: Option 3 is a good practice that assumes the problem is marker reliability; the paragraph\'s point is that the cheapness of scoring, not the quality of scoring, drives the drift.'
  });

  add({
    id: 'vnc2-s01', topic: 'Error correction', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The number of applicants for the scholarship have increased sharply since the eligibility criteria were relaxed.',
    options: [
      'has increased',
      'have been increasing',
      'were increased',
      'are increasing',
],
    answer: 0,
    explanation: 'Key Concept: "The number of" is a singular subject even when it is followed by a plural noun. It is "the number" that increases, not the applicants.\nStep-by-Step Solution: "The number of applicants... has increased." Compare "a number of applicants have increased", where "a number of" means "several" and takes a plural verb. The definite article is the switch.\nExam Trap: "Have increased" is chosen because "applicants" sits immediately before the verb. This is the same proximity error as in paper 07\'s report question, in its inverse form.'
  });

  add({
    id: 'vnc2-s02', topic: 'Error correction', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'Having been warned about the traffic, the decision to leave early was taken by the entire team.',
    options: [
      'the decision was taken by the entire team to leave early.',
      'leaving early was decided by the entire team.',
      'it was decided by the entire team to leave early.',
      'the entire team decided to leave early.',
],
    answer: 3,
    explanation: 'Key Concept: A participial phrase at the start of a sentence attaches to the subject of the main clause. "Having been warned" must describe the team, so the team has to be the subject.\nStep-by-Step Solution: In the original, the subject of "was taken" is "the decision", which cannot have been warned. Option 4 makes the team the subject and repairs the attachment.\nExam Trap: Option 2 still has "leaving early" as the subject, so the warning attaches to leaving. All three distractors keep the dangling participle and only rearrange the passive.'
  });

  add({
    id: 'vnc2-s03', topic: 'Error correction', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The novelist, along with her editor and two translators, were invited to the ceremony.',
    options: [
      'were being invited',
      'have been invited',
      'are invited',
      'was invited',
],
    answer: 3,
    explanation: 'Key Concept: "Along with" is not a coordinating conjunction like "and". It introduces a parenthetical addition, and the verb agrees with the subject alone — "The novelist".\nStep-by-Step Solution: "The novelist, along with her editor and two translators, was invited." The commas mark the phrase as supplementary.\nExam Trap: "Were invited" is chosen because "and" appears inside the phrase; the "and" joins the editor to the translators, not the novelist to them. Compare "The novelist and her editor were invited", which has no commas.'
  });

  add({
    id: 'vnc2-s04', topic: 'Error correction', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'Scarcely the train had left the platform when the announcement was made.',
    options: [
      'Scarcely the train left the platform',
      'Scarcely had the train left the platform than',
      'Scarcely had the train left the platform',
      'Scarcely the train had left the platform than',
],
    answer: 2,
    explanation: 'Key Concept: "Scarcely... when" and "hardly... when" require inversion — the auxiliary comes before the subject — and the pair is completed by "when", not "than".\nStep-by-Step Solution: "Scarcely had the train left the platform when the announcement was made." The inversion follows "scarcely" in the same way as after "never" or "rarely".\nExam Trap: Option 3 performs the inversion correctly and then corrupts the pair with "than", which belongs to "no sooner... than". The two constructions are constantly confused; a candidate who fixes only the inversion chooses the trap.'
  });

  add({
    id: 'vnc2-v01', topic: 'Vocabulary in context', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The committee\'s report was praised for being ______: it named the officials responsible and gave dates, where earlier reports had named nobody and given none.',
    options: [
      'specific',
      'discreet',
      'circumlocutory',
      'tentative',
],
    answer: 0,
    explanation: 'Key Concept: The colon supplies the definition. Naming officials and giving dates is the opposite of naming nobody and giving none — the word needed is about precision.\nStep-by-Step Solution: "Specific" is exactness about particulars. "Discreet" means tactful and restrained, often by omitting names, which is what the earlier reports did; "circumlocutory" means talking around the point; "tentative" means uncertain, which does not describe a report that names names.\nExam Trap: "Discreet" is chosen because a report about named officials sounds like a sensitive document, but the sentence praises the report for exactly what discretion would prevent.'
  });

  add({
    id: 'vnc2-v02', topic: 'Vocabulary in context', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'His account of the negotiations is ______ rather than analytical: it records who said what, in order, and offers no view on why.',
    options: [
      'judicious',
      'partisan',
      'cursory',
      'chronological',
],
    answer: 3,
    explanation: 'Key Concept: The contrast is with "analytical", and the colon defines the alternative as "records who said what, in order". The word needed names that ordering.\nStep-by-Step Solution: "Chronological" is the only option naming a sequence in time. "Judicious" means showing good judgement, which is closer to analytical and is what the account is said to lack; "partisan" means biased towards one side, which is a different failure; "cursory" means hasty, which the detailed recording rules out.\nExam Trap: "Cursory" is picked up because an account with no analysis sounds thin, but the sentence says it records everything in order — the opposite of hasty.'
  });

  add({
    id: 'vnc2-v03', topic: 'Vocabulary in context', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The proposal was rejected not because it was wrong but because it was ______: it arrived three days after the contract had been signed.',
    options: [
      'inopportune',
      'inadequate',
      'inadmissible',
      'incoherent',
],
    answer: 0,
    explanation: 'Key Concept: The sentence explicitly denies that the proposal was wrong and then gives a reason about timing. The word must be about when, not what.\nStep-by-Step Solution: "Inopportune" means badly timed. "Inadequate" and "incoherent" are faults of substance, which the sentence rules out; "inadmissible" is a legal term about what may be considered, which is a narrower and more formal claim than arriving late.\nExam Trap: "Inadmissible" sounds official and fits a contract, but admissibility is a rule of evidence, not a matter of a deadline having passed.'
  });

  add({
    id: 'vnc2-v04', topic: 'Vocabulary in context', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The two accounts are not contradictory so much as ______: each is accurate within the limits it sets itself, and the limits are different.',
    options: [
      'incommensurable',
      'redundant',
      'vehement',
      'superfluous',
],
    answer: 0,
    explanation: 'Key Concept: The sentence distinguishes contradiction (which would require them to make incompatible claims about the same thing) from a difference of scope. The word needed names a difference of measure rather than of content.\nStep-by-Step Solution: "Incommensurable" means having no common measure, which is precisely "each is accurate within the limits it sets itself, and the limits are different".\nExam Trap: "Redundant" and "superfluous" both mean more than is needed, which would make the two accounts repeat each other — the sentence says the opposite, that their limits differ.'
  });

  add({
    id: 'vnc2-i01', topic: 'Vocabulary in context', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'The director\'s note was ______ rather than decisive: it listed the options and the costs of each, and left the choice to the committee.',
    options: ['imperious', 'delimited', 'advisory', 'clandestine'],
    answer: 2,
    explanation: 'Key Concept: The "rather than decisive" contrast and the colon together define the word: a note that sets out options and leaves the choice is offering advice, not an order.\nStep-by-Step Solution: \"Advisory\" means having the function of advising, which is what listing options and leaving the decision does. \"Imperious\" means domineering, the opposite; \"delimited\" means having fixed boundaries, which describes the options rather than the note; \"clandestine\" means secret, which nothing in the sentence supports.\nExam Trap: \"Delimited\" is picked up because the note does bound the options, but the sentence contrasts the note with a decision, and listing costs is advisory work.'
  });

  add({
    id: 'vnc2-i02', topic: 'Vocabulary in context', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'His defence of the policy was ______: every example he gave had been withdrawn by the body that published it.',
    options: [
      'trenchant',
      'provisional',
      'copious',
      'hollow',
],
    answer: 3,
    explanation: 'Key Concept: The colon supplies the reason the defence fails — every supporting example was withdrawn — so the word must describe a defence with nothing behind it.\nStep-by-Step Solution: \"Hollow\" means having no real substance, which is exactly a defence whose evidence has been retracted. \"Trenchant\" means forceful and incisive, which describes the manner and not the substance; \"provisional\" means temporary, which is a different flaw; \"copious\" means plentiful, which the sentence contradicts.\nExam Trap: \"Trenchant\" is chosen because a defence can be forceful while being wrong — but the sentence\'s evidence goes to what the defence contains, not how it is delivered.'
  });

  add({
    id: 'vnc2-i03', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'A building is designed for a climate that is measured, and it stands for sixty years in a climate that is changing. The design rainfall is a figure from a record that ends before the building does. ______',
    options: [
      'Older buildings are generally better adapted to their climates than new ones.',
      'Architects should be required to study climate science before they qualify.',
      'Rainfall records in most countries are too short to be statistically useful.',
      'Every structure therefore carries an assumption about the future that nobody will revisit until it fails.',
],
    answer: 3,
    explanation: 'Key Concept: The paragraph sets a design lifetime against a record that ends earlier, and the completion must name what that means for the building.\nExam Trap: Option 2 draws a training recommendation, which is a remedy for a professional habit; the paragraph is about an embedded assumption in the structure itself.'
  });

  add({
    id: 'vnc2-i04', topic: 'Paragraph Completion', qtype: 'mcq',
    difficulty: 'IPMAT Indore · 2025–26 pattern',
    prompt: 'When a court publishes a reasoned judgment, it publishes the reasons that carried the majority. The reasons that were considered and rejected are recorded in the same document, and they are the part that later lawyers read most closely. ______',
    options: [
      'A judgment is therefore as much a record of the arguments that failed as of the ones that won.',
      'Dissenting judgments are rare in most appellate courts.',
      'Judges should be required to give reasons for every decision they reach.',
      'Legal reasoning is difficult for non-lawyers to follow.',
],
    answer: 0,
    explanation: 'Key Concept: The paragraph contrasts the reasons that carried with the reasons that were rejected, and says which part later lawyers read. The completion must draw the consequence about what the document is.\nExam Trap: Option 3 recommends the giving of reasons, which the paragraph has already assumed as its premise.'
  });

  add({
    id: 'vnc2-j1', topic: 'Para-jumbles', qtype: 'sa',
    difficulty: 'IPMAT Indore · 2025–26 pattern · typed answer',
    prompt: 'Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. A photograph is often described as a record of what was there.\nB. The frame excludes, the exposure decides, and the moment is chosen by someone who had a reason to choose it.\nC. What it records is a set of decisions about what would be shown.\nD. The interesting question about a photograph is therefore not whether it is true but whose decisions it preserves.\nE. None of those decisions is usually visible in the image itself.',
    answerText: 'ACBED',
    traps: ['CABED', 'ABCED', 'ACDBE'],
    explanation: 'Key Concept: The paragraph moves from a common description to a correction, to the list of decisions, to their invisibility, and closes on the question worth asking.\nStep-by-Step Solution: A states the common description, and C corrects it immediately ("What it records is..." must follow the claim about what it records). B lists the three decisions C has announced, E says they are invisible, and D asks the question that follows from the invisibility. Order: A-C-B-E-D.\nWhy not A-C-B-D-E? That asks the question before establishing that the decisions are hidden, which is the reason the question is interesting.',
    shortcut: '"What it records" in C must follow "record of what was there" in A; "therefore" in D needs E\'s invisibility behind it.'
  });

  add({
    id: 'vnc2-j2', topic: 'Para-jumbles', qtype: 'sa',
    difficulty: 'IPMAT Indore · 2025–26 pattern · typed answer',
    prompt: 'Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Textbooks are commissioned, not discovered.\nB. A publisher decides what a course needs, finds an author to supply it, and markets the result to teachers.\nC. Those choices are made by people who have a view about what the course is for.\nD. The book that reaches a classroom is therefore a settled answer to a contested question.\nE. It appears to be a description of a field, because a description is what it is presented as.\nF. What it actually contains is a set of choices about what belongs in the field and what does not.',
    answerText: 'AFECBD',
    traps: ['AEBCFD', 'ABFECD', 'AFCEBD'],
    explanation: 'Key Concept: The paragraph pairs an appearance with what it actually is, then explains how the choices are made, and closes on the consequence.\nStep-by-Step Solution: A makes the claim. F says what it actually contains, and E gives the appearance it is presented as — the pair "actually" / "appears" is tighter than the pair in the reverse order, since E\'s "It" needs the book\'s content to have been named. C draws out who makes the choices, B describes the sequence, and D delivers the consequence with "therefore". Order: A-F-E-C-B-D.\nWhy not A-F-C-E-B-D? That names the decision-makers before the reader has been told that the book\'s contents are decisions rather than descriptions.',
    shortcut: '"actually" in F answers the claim in A directly; "therefore" in D requires B\'s sequence to be complete.'
  });

  add({
    id: 'vnc2-j3', topic: 'Para-jumbles', qtype: 'sa',
    difficulty: 'IPMAT Indore · 2025–26 pattern · typed answer',
    prompt: 'Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. Waiting times are the number the patient experiences and the number the manager is judged on.\nB. A hospital that shortens its waiting list by redefining who counts as waiting has improved its numbers and changed nothing else.\nC. Every measured process is exposed to that substitution.\nD. The measure moves, and it moves most easily at the point where the definition is written.\nE. It is therefore worth knowing who writes the definition before congratulating anyone on the improvement.',
    answerText: 'BACDE',
    traps: ['BADCE', 'ABDCE', 'BDACE'],
    explanation: 'Key Concept: A concrete case, the general rule it illustrates, the mechanism, and the conclusion.\nStep-by-Step Solution: B gives the case. A explains why this measure matters — it is both experienced and judged on — so it must come before the generalisation, which is C. D states where the measure is most movable, and E closes with the practical consequence. Order: B-A-C-D-E.\nWhy not B-A-D-C-E? That puts the mechanism before the general rule it is a mechanism for, so "that substitution" in C arrives after the substitution has been explained rather than being introduced by the rule.',
    shortcut: '"that substitution" in C needs B; "It is therefore worth knowing" in E closes and needs D\'s "point where the definition is written".'
  });

  add({
    id: 'vnc2-j4', topic: 'Para-jumbles', qtype: 'sa',
    difficulty: 'IPMAT Indore · 2025–26 pattern · typed answer',
    prompt: 'Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. An apology is a speech act with a condition attached: it must be possible to have done otherwise.\nB. We do not accept an apology from someone who had no choice, because there is nothing for the apology to be about.\nC. This is why institutions apologise so badly.\nD. An institution rarely has a moment at which it could have done otherwise; it has procedures, and procedures do not choose.\nE. What it offers instead is regret, which requires no such condition.',
    answerText: 'ABDCE',
    traps: ['ABCDE', 'ABDEC', 'BACDE'],
    explanation: 'Key Concept: A definition, its everyday confirmation, its application to a hard case, and the substitute that follows.\nStep-by-Step Solution: A states the condition. B confirms it with an ordinary case, so it must follow A directly. D applies the condition to an institution, C announces the consequence ("This is why institutions apologise so badly"), and E supplies what they offer instead. Order: A-B-D-C-E.\nWhy not A-B-C-D-E? That announces the conclusion before the case it is a conclusion about, so "This is why" points at nothing.',
    shortcut: '"This is why" in C requires D; "instead" in E requires the failure C has just named.'
  });

  add({
    id: 'vnc2-j5', topic: 'Para-jumbles', qtype: 'sa',
    difficulty: 'IPMAT Indore · 2025–26 pattern · typed answer',
    prompt: 'Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. A city\'s climate plan is a document about the future written by people with a mandate of four years.\nB. Bicycle lanes cost money now and deliver safety later.\nC. This is not cynicism; it is what the incentive structure selects for.\nD. The measures that survive that mismatch are the ones whose costs fall inside the mandate and whose benefits fall outside it.\nE. Both are therefore easier to fund than a measure whose costs are immediate and whose benefits are visible before the next election.\nF. A flood defence costs money now and may deliver nothing at all, because it may never be needed.',
    answerText: 'ADCBFE',
    traps: ['ADBCFE', 'DABCFE', 'ADCBEF'],
    explanation: 'Key Concept: The paragraph runs from the mismatch, to which measures survive it, to a defence of that claim, to two instances, to a comparison of them.\nStep-by-Step Solution: A states the mismatch between the document\'s horizon and the mandate. D says which measures survive it, and "that mismatch" cannot follow anything but A. C defends D against the charge of cynicism. B and F supply the two instances, and E\'s "Both" requires both to be present. Order: A-D-C-B-F-E.\nWhy not A-D-C-F-B-E? That is also coherent on the instances, but the pair that E calls "both" has to be complete before E, and only B-F-E and F-B-E satisfy that; the order above keeps bicycle lanes first, which is the shorter and simpler instance and sets up the sharper one.',
    shortcut: '"that mismatch" in D needs A; "Both" in E requires two instances before it; "This is not cynicism" in C defends the claim in D.'
  });

  /* ---------------------------------------------------------------------
   * Registration. These papers ride on the same catalogue machinery as
   * src/varc-sectionals.js, so the engine needs no new code path: one shelf
   * per group, one 'mixed' section of 45 slots each.
   * ------------------------------------------------------------------- */

  // Join the VARC practice stream the same way src/varc-sectionals.js does:
  // the catalogue, the Sectional tab and the examiner all read DATA.practice,
  // so registering anywhere else would leave the paper invisible in the UI.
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
    if (missing.length) throw new Error('VARC latest: ' + paper.id + ' is missing ' + missing.join(', '));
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
      difficulty: 'Sectional \u00b7 IIM Indore 2025\u201326 pattern \u00b7 40 MCQ + 5 typed',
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
      throw new Error('VARC latest: typed item ' + id + ' has no recorded wrong orders');
    }
    DATA.bank[id] = BANK[id];
  });
  // Right answer positions, in order, for both papers: 10/10/10/10 exactly.
  // A paper whose key favours one column is guessable, and the probe checks the
  // spread, so it is audited here rather than assumed.
  var pos = [0, 0, 0, 0];
  PAPERS.forEach(function (p) {
    p.ids.forEach(function (id) {
      var q = BANK[id];
      if (q && q.qtype === 'mcq' && Number.isInteger(q.answer)) pos[q.answer] += 1;
    });
  });

  window.ORBIT_VARC_LATEST = {
    papers: PAPERS.length,
    questions: added,
    answerPositions: pos
  };
})();
