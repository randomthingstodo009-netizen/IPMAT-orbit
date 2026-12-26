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
              ),
              video(
                'https://www.youtube.com/watch?v=j3TIhFzc3Ns',
                'Verbal Ability - Questions Practice | IPMAT Indore Full Day Marathon',
                channel, '6h 19m', 9801, 209,
                'Long-form exam practice that includes idioms, phrasal verbs, grammar and verbal questions',
                'Sana Ma’am, Suyukti Ma’am and Sukanya Ma’am'
              )
            ]
          },
          {
            key: 'vocabulary-in-context',
            name: 'Vocabulary in context & verbal strategy',
            videos: [
              video(
                'https://www.youtube.com/watch?v=Fi9_cCjIDJY',
                'IPMAT 2026: Cracking VERBAL ABILITY | Strategy for IIM Indore',
                'AfterBoards - IPMAT, CUET & BBA Entrance Exams', '9m 01s', 48609, 1918,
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
            name: 'Synonyms & antonyms (IPMAT verbal practice)',
            videos: [video(
              'https://www.youtube.com/watch?v=Hn-4qMIYIvY',
              'Most Important Antonyms and Synonyms | IPMAT 2022 Preparation',
              'Unacademy IPMAT BBA & Hotel Management', '32m 51s', 1262, 29,
              'Explicitly focused on synonyms and antonyms for IPMAT, DUJAT, NPAT and SET'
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
            name: 'RC strategy + solved practice',
            videos: [video(
              'https://www.youtube.com/watch?v=ISi1erqoW8Q',
              'Reading Comprehension - Verbal Ability | IPMAT 2025 Marathon Class',
              channel, '1h 48m 25s', 7450, 124,
              'Dedicated IPMAT RC strategy, question types and guided passage practice', 'Sana Ma’am'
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
            name: 'Parajumbles & sentence ordering (IPMAT practice)',
            videos: [
              video(
                'https://www.youtube.com/watch?v=UzdKLMeVk3k',
                'Error Spotting & Parajumbles - Verbal Ability | IPMAT 2025 Marathon Class',
                channel, '2h 46m 20s', 4956, 119,
                'Dedicated IPMAT class with parajumble and sentence-order practice', 'Brinda Ma’am'
              ),
              video(
                'https://www.youtube.com/watch?v=5VH6vD_6TP8',
                'Complete Verbal Ability in One Shot | JIPMAT Marathon Class',
                channel, '7h 43m', 13039, 342,
                'Broader JIPMAT session also covers para jumbles, sentence correction, fill-in-the-blanks and PYQs',
                'Sana Ma’am, Suyukti Ma’am and Abhyansh Sir'
              )
            ]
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
        name: 'Full-section marathons',
        blurb: 'Long-form, broad verbal ability sessions; use these after picking a specific topic above.',
        topics: [
          {
            key: 'grammar-vocabulary-practice',
            name: 'Grammar, vocabulary + question practice',
            videos: [video(
              'https://www.youtube.com/watch?v=j3TIhFzc3Ns',
              'Verbal Ability - Questions Practice | IPMAT Indore Full Day Marathon',
              channel, '6h 19m', 9801, 209,
              'Includes grammar, idioms, phrasal verbs and exam-style verbal questions',
              'Sana Ma’am, Suyukti Ma’am and Sukanya Ma’am'
            )]
          },
          {
            key: 'complete-va-one-shot',
            name: 'Complete VA one-shot: RC, para jumbles + more',
            videos: [video(
              'https://www.youtube.com/watch?v=5VH6vD_6TP8',
              'Complete Verbal Ability in One Shot | JIPMAT Marathon Class',
              channel, '7h 43m', 13039, 342,
              'Covers RC, para jumbles, sentence correction, fill-in-the-blanks and PYQs',
              'Sana Ma’am, Suyukti Ma’am and Abhyansh Sir'
            )]
          },
          {
            key: 'rohtak-full-day-va',
            name: 'IPMAT Rohtak: full-day VA + PYQs',
            videos: [video(
              'https://www.youtube.com/watch?v=y6nP-Amy6Y8',
              'Verbal Ability PYQs & Most Expected Questions | IPMAT Rohtak Full Day Marathon',
              channel, '8h 06m', 9412, 208,
              'RC, grammar, vocabulary and para-jumble practice for the Rohtak exam',
              'Sana Ma’am, Abhyansh Sir and Sukanya Ma’am'
            )]
          }
        ]
      }
    ]
  };
})();
