/*
 * Topic-curated LRDI video recommendations for Orbit's Learn area.
 * Individual lessons and playlist scope were checked against page titles,
 * descriptions and available transcripts on 18 Dec 2026. Practice-set solutions
 * are labelled as practice, not as complete concept courses. Indore places
 * LR-style questions inside QA; the broader LR shelves here also support
 * Rohtak/JIPMAT preparation.
 */
(function () {
  const video = (url, title, channel, duration, note, views) => ({
    url, title, channel, duration, note: `${duration} · ${note}`,
    ...(views ? { views } : {})
  });
  const iquantaDI = video(
    'https://www.youtube.com/playlist?list=PLxyv2AaZ_OduGTsCI4BEejD-baFRIBnmh',
    'IPMAT Indore Data Interpretation | 100+ solved DI sets',
    'iQuanta', 'Playlist',
    '100+ IPMAT-difficulty sets with step-by-step video solutions; strong for varied timed practice, not a verified foundations course'
  );
  const iquantaLR = video(
    'https://www.youtube.com/playlist?list=PLxyv2AaZ_OduKemJZFk52HnOgkVtBDb8K',
    'Logical Reasoning for IPMAT Rohtak, JIPMAT, CUET & BBA Exams',
    'iQuanta', 'Playlist',
    'Multi-exam topic lessons and practice; not Indore-specific, and Indore LR-style items appear within QA rather than as a separate LR section'
  );

  window.ORBIT_LRDI_VIDEO_LESSONS = {
    areas: [
      {
        key: 'data-interpretation',
        name: 'Data Interpretation',
        blurb: 'Learn how to read tables and charts, translate caselets into data, and solve IPMAT-style multi-question sets. The iQuanta playlist is a set-solution library, not a complete DI theory course.',
        video: iquantaDI,
        videoLabel: '100+ IPMAT DI set solutions',
        additionalVideos: [
          video('https://www.youtube.com/watch?v=POQMTNuMTxE', 'IPMAT Data Interpretation DEMO | IPMAT Indore', 'iQuanta', '51m 47s', 'Concept introduction plus worked chart examples; instructor checks understanding during the lesson; IPMAT-focused', '~20K views at review')
        ],
        topics: [
          {
            key: 'tables-and-data-reading', name: 'Tables & data reading',
            blurb: 'Extract only the needed values, track units, and test constraints systematically.',
            videos: [
              video('https://www.youtube.com/watch?v=7lH3cTpBWTE', 'IPMAT Data Interpretation | Table based DI Set | SET 17', 'iQuanta', '7m 39s', 'One worked table-based puzzle showing structured table reading and clue-case testing; a solved set, not a full table-DI foundations lesson'),
              video('https://www.youtube.com/watch?v=PBYJimm9zhc', '5 Important Data Interpretation (DI) Questions for IPMAT & CAT', 'ACE CAT', '26m 30s', 'Step-by-step IPMAT/CAT table-caselet practice; explains reading the data and calculating only what each question needs')
            ]
          },
          {
            key: 'charts-and-graphs', name: 'Charts & graphs: bar, pie, line',
            blurb: 'Use the broad IPMAT set bank for chart-format practice; individual chart types vary by set.',
            videos: [
              video('https://www.youtube.com/watch?v=POQMTNuMTxE', 'IPMAT Data Interpretation DEMO | IPMAT Indore', 'iQuanta', '51m 47s', 'Works through chart formats and DI examples, with instructor comprehension checks; broader chart practice is in the linked set bank', '~20K views at review'),
              iquantaDI
            ]
          },
          {
            key: 'caselets-and-logical-di', name: 'Caselets & logical DI',
            blurb: 'Turn prose and linked clues into a compact table or case structure before calculating.',
            videos: [
              video('https://www.youtube.com/watch?v=PBYJimm9zhc', '5 Important Data Interpretation (DI) Questions for IPMAT & CAT', 'ACE CAT', '26m 30s', 'Table caselet walkthrough with a focus on interpreting the setup and avoiding unnecessary arithmetic'),
              iquantaDI
            ]
          },
          {
            key: 'venn-and-set-di', name: 'Venn diagrams & set-based DI',
            blurb: 'Practice multi-set data questions and diagram-based counting; playlist entries are solved examples rather than a sequenced theory course.',
            videos: [iquantaDI]
          },
          {
            key: 'data-sufficiency', name: 'Data sufficiency',
            blurb: 'No standalone IPMAT-focused data-sufficiency lesson was verified for this refresh. Use the table and caselet lessons to practise checking whether the given values actually answer each question.',
            videos: []
          },
          {
            key: 'mixed-ipmat-di-sets', name: 'Mixed IPMAT DI set practice',
            blurb: 'Large bank of solved sets across tables, charts, calculations and logical DI; best used after a first pass through concepts.',
            videos: [iquantaDI]
          }
        ]
      },
      {
        key: 'arrangements-and-ordering',
        name: 'Arrangements & Ordering',
        blurb: 'Build a diagram or grid from the clues, then narrow cases. These are useful for the app’s arrangement, floor, ranking and scheduling practice; broader LR practice also supports Rohtak/JIPMAT.',
        topics: [
          {
            key: 'linear-arrangements', name: 'Linear arrangements & seating',
            blurb: 'Rows, facing directions, relative positions and multi-clue arrangements.',
            videos: [
              video('https://www.youtube.com/watch?v=8lKDeCMC4-k', 'IPMAT & BBA Entrance Exam | Logical Reasoning (Seating Arrangement) | IPMAT 2024 Fundamentals', 'Supergrads', '50m 05s', 'IPMAT/BBA-focused fundamentals with practice exercises; the strongest-view IPMAT-specific pick in this topic list', '~11.5K views at review'),
              video('https://www.youtube.com/watch?v=pbe21mnx9Do', 'Logical Reasoning | Linear Arrangements (Easy) | Session 01', 'MBA Pathshala', '31m 22s', 'Popular fundamentals and solved examples for CAT/OMETs; useful broader practice, but not IPMAT-specific', '~53K views at review'),
              video('https://www.youtube.com/watch?v=PmVO8RBeLOs', 'Linear Arrangements Questions | CUCET & IPMAT 2022 Logical Reasoning', 'BYJU’S Exam Prep', '39m 52s', 'Recorded live practice: a five-minute solve window, five follow-up questions, doubt prompts and a score check; less popular, but the clearest attempt-first interaction', '~518 views at review'),
              video('https://www.youtube.com/watch?v=geFqaEI2_3M', 'IPMAT Logical Reasoning (Linear Arrangement) | SET 15', 'iQuanta', '10m 24s', 'Solved IPMAT ordering puzzle with observers on opposite sides; focused set practice')
            ]
          },
          {
            key: 'circular-arrangements', name: 'Circular arrangements',
            blurb: 'Anchor a seat, track clockwise/anticlockwise direction and combine adjacency with opposite-seat clues.',
            videos: [
              video('https://www.youtube.com/watch?v=sZhx2hCBS_c', 'Circular Arrangements Concepts | Logical Reasoning for BBA, IPMAT', 'BYJU’S Exam Prep', '28m 20s', 'IPMAT-labelled concept session on circular-arrangement strategy with important questions'),
              video('https://www.youtube.com/watch?v=QGA1KE2GkE8', 'Logical Reasoning: 50 Most Imp Questions for IPMAT & JIPMAT 2025 | Part-02', 'Career Launcher IPM', '28m 09s', 'Mixed LR practice includes a worked circular seating set; not a circular-arrangement-only lesson'),
              video('https://www.youtube.com/watch?v=myMUusyOBiI', 'Logical Reasoning | Circular Arrangement | Session 01', 'MBA Pathshala', '36m 16s', 'Popular instructor-led fundamentals and worked examples; aimed at CAT/OMET aspirants, so use as broader LR practice rather than IPMAT-specific prep', '~14.9K views at review')
            ]
          },
          {
            key: 'floor-and-building-puzzles', name: 'Floors & building puzzles',
            blurb: 'Set up the floor sequence first, then track restrictions and test the remaining cases.',
            videos: [video('https://www.youtube.com/watch?v=FE8pOi40kho', 'Floor Based Data Arrangements | IPMAT 2024 Exam Prep', 'Supergrads', '11m 25s', 'Beginner-oriented explanation of a seven-floor arrangement with case-splitting; Hindi-led session')]
          },
          {
            key: 'ranking-sequence-scheduling', name: 'Ranking, sequence & scheduling',
            blurb: 'The closest verified picks are ordering/arrangement examples; neither is presented as a complete ranking-and-scheduling concept course.',
            videos: [
              video('https://www.youtube.com/watch?v=geFqaEI2_3M', 'IPMAT Logical Reasoning (Linear Arrangement) | SET 15', 'iQuanta', '10m 24s', 'Sequence-based ordering puzzle solved step by step; useful adjacent practice, not a dedicated ranking lesson'),
              iquantaLR
            ]
          },
          {
            key: 'matrix-attribute-grids', name: 'Matrix & attribute grids',
            blurb: 'Use a grid to cross-reference people and attributes. The linked materials are mixed arrangement practice, not a dedicated matrix-course video.',
            videos: [iquantaLR, iquantaDI]
          }
        ]
      },
      {
        key: 'logical-reasoning-foundations',
        name: 'Logical Reasoning Foundations',
        blurb: 'Focused topic lessons for the nine LR families represented in Orbit’s topic practice. IPMAT Indore has no separate LR section; these fundamentals also cover broader Rohtak/JIPMAT-style LR.',
        video: iquantaLR,
        videoLabel: 'IPMAT Rohtak / JIPMAT logical reasoning playlist',
        topics: [
          {
            key: 'blood-relations', name: 'Blood relations',
            blurb: 'Translate each relationship link into a family tree before identifying the requested relation.',
            videos: [
              video('https://www.youtube.com/watch?v=n8nxjhOYXxY', 'Blood Relations | Tricks & Shortcut | Session 01', 'MBA Pathshala', '47m 50s', 'Live-session-style question practice with worked blood-relation problems; popular, but targets NMAT/SNAP/CMAT and other OMETs rather than IPMAT specifically', '~169K views at review'),
              video('https://www.youtube.com/watch?v=inyjnbSmjEM', 'Blood Relations Basic Concept & Tricks', 'CUET by Gokul Chhabra', '24m 55s', 'Foundational concept lesson explicitly listing IPMAT among target exams; the more exam-aligned choice')
            ]
          },
          {
            key: 'calendar-reasoning', name: 'Calendar reasoning',
            blurb: 'Odd days, leap-year rules and weekday calculation; check century-year exceptions carefully.',
            videos: [video('https://www.youtube.com/watch?v=-r-vB24QjMU', 'Calendars | LRDI Groundwork | LRDI for OMETs', 'MBA Wallah', '52m 26s', 'Concepts, common misconceptions, examples and shortcuts; description explicitly names IPMAT Rohtak and JIPMAT, so treat as broader LR preparation rather than Indore-specific')]
          },
          {
            key: 'clock-reasoning', name: 'Clock reasoning',
            blurb: 'Clock-angle and time-based reasoning practice.',
            videos: [video('https://www.youtube.com/watch?v=bzvvJAEv4lw', 'IPMAT & BBA Entrance Exam | Logical Reasoning (Clocks) Questions', 'Supergrads', '49m 40s', 'Topic-focused clock questions and solving strategies for IPMAT/BBA exams')]
          },
          {
            key: 'coding-decoding', name: 'Coding–decoding',
            blurb: 'Identify the mapping rule from overlapping examples, then apply it consistently.',
            videos: [
              video('https://www.youtube.com/watch?v=FNLYU79zTM0', 'IPMAT Logical Reasoning | Coding & Decoding | IPMAT Preparation Series 2022', 'Supergrads', '1h 08m 25s', 'IPMAT-focused topic lesson with coding patterns and examples'),
              video('https://www.youtube.com/watch?v=BfAjD4wmWhg', 'IPMAT Indore Logical Reasoning Coding Decoding SET 8', 'iQuanta', '10m 15s', 'Detailed solved coding set using overlapping word/code clues; set practice rather than broad concept coverage')
            ]
          },
          {
            key: 'dice-and-cubes', name: 'Dice & cubes',
            blurb: 'The linked lesson covers cube structure and cutting/painting logic; it does not establish full coverage of every dice-rotation question type.',
            videos: [
              video('https://www.youtube.com/watch?v=jIYUBSGzbZM', 'IPMAT Logical Reasoning | Cubes Dice Cutting', 'iQuanta', '14m 34s', 'Explains cube faces, edges, vertices and cutting-piece cases; specifically cube-cutting, not a complete dice-and-cubes course'),
              video('https://www.youtube.com/watch?v=nP8bApsktZ8', 'IPMAT 2026: Logical Reasoning | Painting a Cube', 'LPT', '50m 56s', 'Focused painted-cube lesson; complements cube cutting but does not cover all dice types')
            ]
          },
          {
            key: 'directions-distance', name: 'Directions & distance',
            blurb: 'Track turns and relative direction on a quick compass sketch before calculating displacement.',
            videos: [video('https://www.youtube.com/watch?v=jOCe_N8lWhg', 'Directions Basic Concept & Tricks | Logical Reasoning', 'CUET by Gokul Chhabra', '28m 20s', 'Foundational directions concepts and worked problems; description explicitly includes IPMAT among target exams')]
          },
          {
            key: 'syllogisms', name: 'Syllogisms (supplementary LR)',
            blurb: 'Useful broader LR fundamentals; not a named generated LRDI topic shelf in Orbit and not an Indore-specific section.',
            videos: [video('https://www.youtube.com/watch?v=Du2SRfoZHls', 'Syllogism Concepts | Logical Reasoning for BBA, IPMAT', 'BYJU’S Exam Prep', '38m 05s', 'Concept lesson introduces premise diagrams and common inference traps; BBA/IPMAT-labelled supplementary LR')]
          },
          {
            key: 'mixed-lr-puzzles', name: 'Mixed LR puzzles & review',
            blurb: 'Broad revision and solved examples; use only after focused topic learning, since topic coverage varies by session.',
            videos: [
              video('https://www.youtube.com/watch?v=6AscGJwvjws', 'Mastering Logical Reasoning for IPMAT & JIPMAT | High-Weightage Topics Decoded!', 'Supergrads', '47m 20s', 'Broad topic overview; not verified as covering every Orbit topic'),
              video('https://www.youtube.com/watch?v=ierXQYCCzsU', 'Logical Reasoning - Mini Marathon for IPMAT Indore & Rohtak 2025', 'Supergrads', '2h 51m 48s', 'Long mixed LR practice and explanations; review resource, not a substitute for topic lessons'),
              iquantaLR
            ]
          }
        ]
      },
      {
        key: 'indore-exam-context',
        name: 'IPMAT Indore Set Practice',
        blurb: 'Indore LR-style questions are embedded in QA rather than offered as a separate LR section. Use these worked sets to practise the exam context; they are examples, not a promise of a fixed topic mix.',
        topics: [
          {
            key: 'indore-lr-pyq-style', name: 'Indore LR-style worked examples',
            blurb: 'Short solved examples and mixed practice alongside the app’s Indore DI/LR set banks.',
            videos: [
              video('https://www.youtube.com/watch?v=d0ncdSvvr0U', 'IPMAT 2026 | Most Expected LR Questions – 5 | Logical Reasoning Practice & Solutions', 'PRATHAM Test Prep', '13m 17s', 'Works through an election-votes puzzle and notes that LR-style questions can appear within Indore QA MCQs; one example, not a topic course'),
              video('https://www.youtube.com/watch?v=vwXV3ctNvCA', 'IPMAT 2021 Indore Q26 video solution', 'DoubtPucho', '16s', 'Single-question walkthrough only; use as a quick example, not instruction'),
              iquantaDI
            ]
          }
        ]
      }
    ]
  };
})();
