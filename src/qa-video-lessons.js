/*
 * Fresh IPMAT-labelled lessons are additions to the full QA catalog built by
 * src/qa-formulas.js. Keep that catalog's Practice-matched areas and topics as
 * the source of truth; replacing it here would hide every other QA lesson.
 */
(function () {
  'use strict';
  const catalog = window.ORBIT_QA_VIDEO_LESSONS;
  if (!catalog || !Array.isArray(catalog.areas)) return;

  const additions = [
    {
      area: 'Algebra',
      topic: 'Quadratics & Polynomials',
      video: {
        url: 'https://www.youtube.com/watch?v=JX_lzWofTIM',
        title: 'IPMAT 2027 Quant Zero To Hero | Algebra: Quadratic Equations | Complete Concepts & Indore PYQs',
        channel: 'SuperGrads IPMAT Coaching by Toprankers',
        instructor: 'Tapesh Saxena Sir',
        note: '37m 08s · Recent IPMAT 2027 class covering factorisation, quadratic formula, sum and product of roots, discriminant, and solved exam-style questions.',
        subject: 'Recent IPMAT 2027 lesson'
      }
    },
    {
      area: 'Modern Maths',
      topic: 'Matrices & Determinants',
      video: {
        url: 'https://www.youtube.com/watch?v=deDlau_gKuE',
        title: 'IPMAT 2027 Quant: Matrices & Determinants | IPMAT MasterQuest 3.0 1st Class',
        channel: 'IPMAT Wallah',
        instructor: 'Vineet Kakriya Sir',
        note: '1h 51m 25s · Recent IPMAT 2027 class introducing matrices, operations, and worked questions; the description previews determinants and inverse for the next class.',
        subject: 'Recent IPMAT 2027 lesson'
      }
    }
  ];

  additions.forEach(({ area: areaName, topic: topicName, video }) => {
    const area = catalog.areas.find(item => item.name === areaName);
    const topic = area && area.topics.find(item => item.name === topicName);
    if (!topic) return;
    const videos = Array.isArray(topic.videos)
      ? topic.videos
      : topic.video ? [topic.video] : [];
    if (!videos.some(item => item.url === video.url)) videos.push(video);
    topic.videos = videos;
  });
})();
