/*
 * Topic-by-topic VARC picks. Video pages were checked for title, channel,
 * length, topic coverage, views and likes on 18 Dec 2026. Counts are a dated
 * snapshot and can move over time. Foundational general-English lessons are
 * explicitly labelled; exam-specific lessons are not implied where absent.
 */
(function () {
  const channel = 'Supergrads IPMAT, BBA & UG Entrances';
  const snapshot = 'Stats snapshot: 18 Dec 2026';
  const video = (url, title, channelName, duration, views, likes, note, instructor) => ({
    url, title, channel: channelName, duration, views, likes, instructor,
    note: `${duration} · ${views.toLocaleString('en-IN')} views · ${likes.toLocaleString('en-IN')} likes · ${note} · ${snapshot}`
  });

  window.ORBIT_VARC_VIDEO_LESSONS = {
    areas: [
      {
        key: 'grammar-usage',
        name: 'Grammar & Usage',
        blurb: 'Build grammar foundations, then move into IPMAT-relevant usage and error spotting.',
        topics: [
          {
            key: 'nouns',
            name: 'Nouns: types & identification (foundation)',
            videos: [
              video(
                'https://www.youtube.com/watch?v=F0ESmyMenCQ',
                'Types of Nouns in English - Grammar Lesson',
                'Woodward English', '14m 40s', 828906, 14799,
                'General-English foundation, not IPMAT-specific; explains common, proper, countable, uncountable, concrete, abstract, compound and collective nouns'
              ),
              video(
                'https://www.youtube.com/watch?v=v9fCKTwytJA',
                'Parts of Speech in English | English Word Classes | Learn English Grammar',
                'Woodward English', '19m 24s', 1491658, 21049,
                'General-English foundation, not IPMAT-specific; noun section starts at 2:23 and includes examples'
              )
            ]
          },
          {
            key: 'verbs',
            name: 'Verbs: role & examples (foundation)',
            videos: [
              video(
                'https://www.youtube.com/watch?v=szb4FJHakIk',
                '10 common verbs followed by infinitives - English Grammar for Beginners',
                'English with Alex · engVid', '6m 02s', 365564, 4152,
                'General-English foundation, not IPMAT-specific; focused examples of verb + infinitive patterns, with a quiz'
              ),
              video(
                'https://www.youtube.com/watch?v=v9fCKTwytJA',
                'Parts of Speech in English | English Word Classes | Learn English Grammar',
                'Woodward English', '19m 24s', 1491658, 21049,
                'General-English foundation, not IPMAT-specific; verb section starts at 8:17 and includes examples'
              )
            ]
          },
          {
            key: 'verb-tenses',
            name: 'Verb tenses (foundational grammar)',
            videos: [
              video(
                'https://www.youtube.com/watch?v=cGb4qwKV-to',
                'ALL 12 Verb Tenses in English… EXPLAINED!',
                'English with Greg', '25m 19s', 793998, 24053,
                'General-English foundation, not IPMAT-specific; clear overview of form and use across all 12 tenses'
              ),
              video(
                'https://www.youtube.com/watch?v=um1dg2DuJ7g',
                'IPMAT 2027 Grammar | Master Tenses for IPMAT | Past, Present & Future',
                'RODHA IPMAT', '47m 05s', 1010, 11,
                'Explicitly IPMAT-focused tense class and practice; lower audience numbers than the foundation lesson'
              )
            ]
          },
          {
            key: 'subject-verb-agreement',
            name: 'Subject–verb agreement (IPMAT focus)',
            videos: [
              video(
                'https://www.youtube.com/watch?v=rZZS2rRNicc',
                'Sub-Verb Agreement – Most Asked Topic with Concepts & Practice Questions | IPMAT Indore 2026 Prep',
                channel, '33m 35s', 1585, 57,
                'Dedicated IPMAT Indore class with concepts, common traps and exam-style practice', 'Abhyansh Sir'
              ),
              video(
                'https://www.youtube.com/watch?v=FCPvd1MFEi8',
                'GRAMMAR | VARC | ONE SHOT | IPMAT + JIPMAT 2025 PREPARATION',
                'IPMAT Wallah', '1h 34m 50s', 53425, 599,
                'Popular exam-focused class; SVA plus pronouns, modifiers, parallel structure, idioms and phrasal verbs'
              )
            ]
          },
          {
            key: 'pronouns-modifiers-parallelism',
            name: 'Pronouns, modifiers & parallel structure',
            videos: [video(
              'https://www.youtube.com/watch?v=FCPvd1MFEi8',
              'GRAMMAR | VARC | ONE SHOT | IPMAT + JIPMAT 2025 PREPARATION',
              'IPMAT Wallah', '1h 34m 50s', 53425, 599,
              'IPMAT/JIPMAT concepts and practice; chaptered sections for pronoun agreement, ambiguity, modifiers and parallelism'
            )]
          }
        ]
      },
      {
        key: 'vocabulary-idioms',
        name: 'Vocabulary & Idioms',
        blurb: 'Focused word knowledge and phrase usage, with the exam connection stated on each pick.',
        topics: [
          {
            key: 'idioms-phrases',
            name: 'Idioms & phrases (concepts + IPMAT PYQs)',
            videos: [
              video(
                'https://www.youtube.com/watch?v=7dEvCJhYjuM',
                'Idioms & Phrases for Competitive Exams | Concepts & IPMAT PYQs',
                channel, '19m 02s', 4094, 108,
                'IPMAT-focused idiom meanings, usage, memory cues and previous-year questions', 'Sana Ma’am'
              )
            ]
          },
          {
            key: 'vocabulary-foundation',
            name: 'Vocabulary foundations (general English)',
            videos: [video(
              'https://www.youtube.com/watch?v=mCrVGOoG5ps',
              'English Vocabulary for IPMAT | Vocab Shocab',
              'SuperGrads', '7m 40s', 867, 29,
              'General-English foundation, not IPMAT-specific; advertised for IPMAT and other exams, and teaches prefixes with example words rather than a current IPMAT question set'
            )]
          },
          {
            key: 'vocabulary-in-context',
            name: 'Vocabulary in context & verbal strategy',
            videos: [
              video(
                'https://www.youtube.com/watch?v=Fi9_cCjIDJY',
                'IPMAT 2026: Cracking VERBAL ABILITY | Strategy for IIM Indore',
                'AfterBoards - IPMAT, CUET & BBA Entrance Exams', '9m 01s', 48623, 1918,
                'IPMAT Indore strategy with dedicated advice on vocabulary, phrasal verbs, idioms and reading'
              ),
              video(
                'https://www.youtube.com/watch?v=z13Eyjhde_0',
                'Ace Your English Vocab | IPMAT 2022 Verbal Ability | Episode 3',
                'BYJU’S Exam Prep: IPM, CUET & All BBA Exams', '21m 30s', 397, 24,
                'IPMAT-labeled vocabulary practice using roots and etymology; older class with modest audience'
              )
            ]
          },
          {
            key: 'synonyms-antonyms',
            name: 'Synonyms & antonyms (IPMAT 2027 practice)',
            videos: [video(
              'https://www.youtube.com/watch?v=Ukgq1xxbSGA',
              'IPMAT 2027 Vocabulary | Synonyms & Antonyms | Most Important Words',
              'Career Launcher IPM', '12m 03s', 167, 5,
              'Explicitly IPMAT 2027-targeted short practice set: 15 synonym and 15 antonym questions; low view/like counts are shown only as context, not a quality verdict'
            )]
          },
          {
            key: 'one-word-substitution',
            name: 'One-word substitution (IPM entrance practice)',
            videos: [video(
              'https://www.youtube.com/watch?v=mv8Hk1geLGU',
              'One Word Substitutions | English Grammar | BBA & IPM Exams 2022',
              'BYJU’S Exam Prep: IPM, CUET & All BBA Exams', '35m 40s', 409, 24,
              'BBA/IPM-labeled question practice; older class with modest audience'
            )]
          }
        ]
      },
      {
        key: 'reading-comprehension',
        name: 'Reading Comprehension',
        blurb: 'Practice passage strategy, question types and comprehension for IPMAT verbal ability.',
        topics: [
          {
            key: 'rc-strategy-and-practice',
            name: 'IPMAT-level RC strategy + practice',
            videos: [video(
              'https://www.youtube.com/watch?v=_1_q0c1OpSo',
              'IPMAT Reading Comprehension | Exact IPMAT Level RCs',
              'iQuanta IPMAT Preparation', '54m 18s', 1607, 35,
              'Dedicated IPMAT-level passage practice; teaches cluster reading, paragraph summaries and critical-reasoning approach'
            )]
          },
          {
            key: 'rc-verbal-strategy',
            name: 'RC in the wider IPMAT verbal section',
            videos: [video(
              'https://www.youtube.com/watch?v=Fi9_cCjIDJY',
              'IPMAT 2026: Cracking VERBAL ABILITY | Strategy for IIM Indore',
              'AfterBoards - IPMAT, CUET & BBA Entrance Exams', '9m 01s', 48609, 1918,
              'IPMAT Indore strategy on reading speed, comprehension, passage approach and mock choices'
            )]
          }
        ]
      },
      {
        key: 'sentence-skills',
        name: 'Sentence Skills',
        blurb: 'High-frequency IPMAT Indore items: sentence completion, correction and logical ordering.',
        topics: [
          {
            key: 'sentence-completion',
            name: 'Sentence completion & fill in the blanks',
            videos: [video(
              'https://www.youtube.com/watch?v=RMqLFutZetU',
              'IPMAT Daily Practice Series | Verbal Ability | Fill in the Blanks 1',
              'IPMAT Preparation - iQuanta', '1h 05m 05s', 15316, 246,
              'Exam-focused IPMAT verbal practice for fill-in-the-blank questions and contextual word choice'
            )]
          },
          {
            key: 'error-spotting',
            name: 'Error spotting & sentence correction (IPMAT practice)',
            videos: [video(
              'https://www.youtube.com/watch?v=UzdKLMeVk3k',
              'Error Spotting & Parajumbles - Verbal Ability | IPMAT 2025 Marathon Class',
              channel, '2h 46m 20s', 4956, 119,
              'Dedicated IPMAT class; use the grammar/error-spotting portion for sentence correction practice', 'Brinda Ma’am'
            )]
          },
          {
            key: 'parajumbles',
            name: 'Parajumbles & sentence ordering (IPMAT techniques)',
            videos: [video(
              'https://www.youtube.com/watch?v=ljco6MLlulA',
              'Para Jumbles | Verbal Ability for IPMAT 2026 | High-Accuracy Techniques',
              'Career Launcher', '21m 32s', 95, 7,
              'Focused IPMAT lesson with concrete ordering cues: opening sentences, mandatory pairs, pronoun links, cause/effect and connectors; engagement is context, not a quality score'
            )]
          }
        ]
      },
      {
        key: 'critical-reasoning',
        name: 'Critical Reasoning',
        blurb: 'Argument-based reasoning practice from an IPMAT/BBA verbal ability class.',
        topics: [
          {
            key: 'arguments-strengthen-weaken',
            name: 'Strengthen / weaken arguments',
            videos: [video(
              'https://www.youtube.com/watch?v=FdlYF3MRXTE',
              'Ace Critical Reasoning | IPMAT/CUET/SET BBA Verbal Ability',
              'BYJU’S Exam Prep: IPM, CUET & All BBA Exams', '37m 53s', 735, 44,
              'IPMAT/BBA-focused argument evaluation lesson with worked strengthen/weaken questions'
            )]
          }
        ]
      },
      {
        key: 'full-section-marathons',
        name: 'Extended IPMAT practice & PYQs',
        blurb: 'A targeted previous-year-question walkthrough, not an all-day marathon. Start with the relevant topic lessons for instruction.',
        topics: [
          {
            key: 'ipmat-va-pyqs',
            name: 'IPMAT verbal ability: 2023 PYQ walkthrough',
            videos: [video(
              'https://www.youtube.com/watch?v=IG5iBza1Bic',
              'IPMAT 2024 Preparation | PYQs 2023 Verbal Ability Questions (1to24)',
              channel, '1h 04m 01s', 9950, 228,
              'Exam-specific walkthrough of 2023 verbal-ability previous-year questions with question-selection and attempt strategy'
            )]
          }
        ]
      }
    ]
  };

  const catalog = window.ORBIT_VARC_VIDEO_LESSONS;
  const area = key => catalog.areas.find(entry => entry.key === key);
  const topic = (areaKey, topicKey) => area(areaKey).topics.find(entry => entry.key === topicKey);
  const stats = 'Stats snapshot: 18 Dec 2026';

  // Add practice-led picks alongside the existing focused lessons. Keep each
  // entry explicit about exam scope and whether it is instruction, practice or PYQ.
  area('grammar-usage').topics.push({
    key: 'mixed-ipmat-grammar-practice',
    name: 'Mixed IPMAT/JIPMAT grammar question practice',
    videos: [video(
      'https://www.youtube.com/watch?v=ZPT-oYkVGzA',
      'Verbal Ability: 50 Most Important Questions for IPMAT & JIPMAT 2025 | Part-04 | Career Launcher IPM',
      'Career Launcher IPM BBA', '42m 40s', 327, 17,
      'Mixed verbal session; transcript confirms 20 concept-led grammar MCQs (including SVA, tenses, prepositions, modifiers and error spotting); not a 50-question grammar-only class'
    )]
  });
  topic('sentence-skills', 'parajumbles').videos.push(video(
    'https://www.youtube.com/watch?v=bBiWHFL9INY',
    'IPMAT & BBA Entrance Exam | Verbal Ability (Para jumbles) Questions | IPMAT 2024',
    channel, '49m 45s', 2103, 96,
    'IPMAT/BBA-focused strategy plus parajumble practice questions; dated metrics are context, not a quality verdict'
  ));
  topic('reading-comprehension', 'rc-strategy-and-practice').videos.push(
    video(
      'https://www.youtube.com/watch?v=HBViB8jknG4',
      'How to solve IPMAT Reading Comprehension | IPMAT Verbal Ability',
      'iQuanta IPMAT Preparation', '42m 22s', 1909, 36,
      'IPMAT-labeled RC lesson/practice; checked transcript starts with vocabulary-in-context and fact-based question types, so full-passage coverage is not claimed'
    ),
    video(
      'https://www.youtube.com/watch?v=4QBDL_vV_dQ',
      'YOUTUBE LIVE | RC Practice Previous Year Papers Part 2 | CUET & IPMAT Preparation',
      'TathaGat', '35m 24s', 69, 1,
      'Guided RC previous-year-paper walkthrough with CUET/IPMAT cross-exam scope; low engagement snapshot is context only'
    ),
    video(
      'https://www.youtube.com/watch?v=FdJO9hzvoes',
      'IPMAT & BBA Entrance Exam | Verbal Ability (Reading Comprehension) Questions | IPMAT 2024 Exam',
      'Supergrads IPMAT, BBA & UG Entrances', '42m 05s', 2497, 79,
      'Multi-exam RC foundations, strategy and guided question practice; useful for IPMAT but not exclusively IPMAT-specific'
    )
  );
  area('full-section-marathons').topics.push({
    key: 'ipmat-rohtak-verbal-marathon',
    name: 'IPMAT Rohtak verbal PYQs + mixed question marathon',
    videos: [video(
      'https://www.youtube.com/watch?v=y6nP-Amy6Y8',
      'Verbal Ability PYQs & Most Expected Questions - IPMAT Rohtak 2025 📚| Full Day IPMAT Marathon Class 🎯',
      'Supergrads IPMAT, BBA & UG Entrances', '8h 06m 45s', 9412, 208,
      'Long-form Rohtak-focused mix: PYQs and expected questions across RC, grammar, vocabulary and para completion; broad practice session, not a complete course'
    )]
  });

  // Make the date basis visible in the catalog data for any future edits.
  catalog.statsSnapshot = stats;
})();
