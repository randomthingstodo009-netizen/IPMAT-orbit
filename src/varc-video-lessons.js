/*
 * Curated VARC video picks. The first-party YouTube watch pages were checked
 * for video duration, topic coverage, views and likes on 18 Dec 2026. Counts
 * are a dated snapshot and can move over time; only subject-aligned long-form
 * classes with substantial view/like counts are included.
 */
(function () {
  const channel = 'Supergrads IPMAT, BBA & UG Entrances';
  const snapshot = 'Stats snapshot: 18 Dec 2026';
  window.ORBIT_VARC_VIDEO_LESSONS = {
    areas: [
      {
        key: 'reading-comprehension',
        name: 'Reading Comprehension',
        blurb: 'A dedicated IPMAT RC marathon with passage strategy and solved practice.',
        topics: [
          {
            key: 'rc-strategy-and-practice',
            name: 'RC strategy + solved practice',
            videos: [{
              url: 'https://www.youtube.com/watch?v=ISi1erqoW8Q',
              duration: '1h 48m', views: 7450, likes: 124,
              title: 'Reading Comprehension - Verbal Ability | IPMAT 2025 Marathon Class',
              channel,
              instructor: 'Sana Ma’am',
              note: '1h 48m · 7,450 views · 124 likes · dedicated IPMAT RC strategy and guided passage practice · ' + snapshot
            }]
          }
        ]
      },
      {
        key: 'verbal-ability',
        name: 'Verbal Ability',
        blurb: 'Long-form, exam-focused practice—not short generic English clips.',
        topics: [
          {
            key: 'grammar-vocabulary-practice',
            name: 'Grammar, vocabulary + question practice',
            videos: [{
              url: 'https://www.youtube.com/watch?v=j3TIhFzc3Ns',
              duration: '6h 19m', views: 9801, likes: 209,
              title: 'Verbal Ability - Questions Practice | IPMAT Indore Full Day Marathon',
              channel,
              instructor: 'Sana Ma’am, Suyukti Ma’am and Sukanya Ma’am',
              note: '6h 19m · 9,801 views · 209 likes · the class includes grammar, idioms, phrasal verbs and exam-style questions · ' + snapshot
            }]
          },
          {
            key: 'complete-va-one-shot',
            name: 'Complete VA one-shot: RC, para jumbles + more',
            videos: [{
              url: 'https://www.youtube.com/watch?v=5VH6vD_6TP8',
              duration: '7h 43m', views: 13039, likes: 342,
              title: 'Complete Verbal Ability in One Shot | JIPMAT Marathon Class',
              channel,
              instructor: 'Sana Ma’am, Suyukti Ma’am and Abhyansh Sir',
              note: '7h 43m · 13,039 views · 342 likes · covers RC, para jumbles, sentence correction, fill-in-the-blanks and PYQs · ' + snapshot
            }]
          }
        ]
      },
      {
        key: 'full-section-marathons',
        name: 'Full-section marathons',
        blurb: 'A complete, long-form verbal ability session built around IPMAT Rohtak PYQs and expected questions.',
        topics: [
          {
            key: 'rohtak-full-day-va',
            name: 'IPMAT Rohtak: full-day VA + PYQs',
            videos: [{
              url: 'https://www.youtube.com/watch?v=y6nP-Amy6Y8',
              duration: '8h 06m', views: 9412, likes: 208,
              title: 'Verbal Ability PYQs & Most Expected Questions | IPMAT Rohtak Full Day Marathon',
              channel,
              instructor: 'Sana Ma’am, Abhyansh Sir and Sukanya Ma’am',
              note: '8h 06m · 9,412 views · 208 likes · RC, grammar, vocabulary and para-jumble practice · ' + snapshot
            }]
          }
        ]
      }
    ]
  };
})();
