/*
 * Topic-curated Quantitative Ability video picks for Orbit's Learn area.
 * These are recent, explicitly IPMAT 2027-labelled classes with worked
 * examples. The catalogue intentionally starts small rather than padding
 * topics with generic or unverified YouTube links.
 */
(function () {
  'use strict';
  const video = (url, title, channel, duration, note, instructor) => ({
    url, title, channel, duration, note, instructor
  });

  window.ORBIT_QA_VIDEO_LESSONS = {
    areas: [
      {
        key: 'algebra',
        name: 'Algebra',
        blurb: 'Start with core equation concepts and then practise IPMAT-style applications.',
        topics: [
          {
            key: 'quadratic-equations',
            name: 'Quadratic equations',
            blurb: 'Concepts, roots, discriminant, relationships between roots and worked IPMAT-style questions.',
            videos: [
              video(
                'https://www.youtube.com/watch?v=JX_lzWofTIM',
                'IPMAT 2027 Quant Zero To Hero | Algebra: Quadratic Equations | Complete Concepts & Indore PYQs',
                'SuperGrads IPMAT Coaching by Toprankers',
                '37m 08s',
                'Recent IPMAT 2027 class covering factorisation, quadratic formula, sum/product of roots, discriminant and solved exam-style questions.',
                'Tapesh Saxena Sir'
              )
            ]
          }
        ]
      },
      {
        key: 'higher-mathematics',
        name: 'Higher Mathematics',
        blurb: 'Topic-specific classes for the higher-maths portion of IPMAT Indore QA.',
        topics: [
          {
            key: 'matrices',
            name: 'Matrices',
            blurb: 'Matrix notation, types, operations, multiplication and practice problems.',
            videos: [
              video(
                'https://www.youtube.com/watch?v=deDlau_gKuE',
                'IPMAT 2027 Quant: Matrices & Determinants | IPMAT MasterQuest 3.0 1st Class',
                'IPMAT Wallah',
                '1h 51m 25s',
                'Recent IPMAT 2027 class with a structured introduction to matrices, operations and worked questions. The description previews determinants and inverse for the next class.',
                'Vineet Kakriya Sir'
              )
            ]
          }
        ]
      }
    ]
  };
})();
