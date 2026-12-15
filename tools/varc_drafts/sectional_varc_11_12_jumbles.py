"""Reviewable authoring: digit-keyed jumbles; text in reading order, scramble is printed order.

Check alternative sequences semantically before publication. scramble entries are
zero-based indices of the reading-order sentences. The key is derived, never typed.
"""
ITEMS = {
11: [
{
 'sentences': [
 'For centuries, navigators determined a ship’s latitude by measuring the height of the Sun or a familiar star above the horizon, provided the sky was clear enough to see it.',
 'Longitude was harder to establish at sea, because the navigator needed to know the time at a fixed reference point as well as the local time, which could be estimated from the Sun’s position on the day of the observation.',
 'A marine chronometer provided that reference: carried aboard, it kept the time of a known port even as the ship moved east or west.',
 'Its mechanism was designed to remain accurate despite changes in temperature and the motion of the ship, conditions that defeated many ordinary clocks.',
 'Only with that reliability could the comparison between the chronometer and local noon give sailors a time difference from the port and hence an estimate of longitude.'
 ], 'scramble':[2, 4, 0, 3, 1],
 'reason':'Sentence 3 introduces latitude and 5 contrasts the harder longitude problem. Sentence 1 supplies the chronometer; 4 explains its reliability, which sentence 2 then makes a condition for the final comparison.',
},
{
 'sentences': [
 'Many cities have converted disused railway lines into public walking routes, preserving a corridor that might otherwise have been built over as the surrounding neighbourhoods became denser and demand for land increased.',
 'Yet an apparently continuous path on a map may be interrupted by busy roads where the former track crossed at street level, rather than passing above or below the traffic on a bridge or through a tunnel.',
 'Those crossings can discourage people from using the route for everyday journeys, even when the rest of it is pleasant and well maintained.',
 'A project assessed only by the length of path completed may therefore look successful while leaving the most consequential breaks untreated.'
 ], 'scramble':[1, 3, 0, 2],
 'reason':'The proposal in 3 supplies the path that the contrast in 1 qualifies. Sentence 4 refers back to the crossings in 1; sentence 2 concludes why counting length alone misses them.',
},
{
 'sentences': [
 'A seed bank stores seeds from many varieties so that plant diversity is not lost when a crop falls out of cultivation or when a disease destroys the plants being grown in a particular region.',
 'But storage is not indefinite: even under controlled conditions, seeds gradually lose the ability to germinate, and this loss may take place at different rates in different species.',
 'Staff therefore test a sample from each batch and grow replacement plants when the proportion that sprouts falls below a threshold.',
 'Those replacement plants are grown to maturity and allowed to produce fresh seeds before the old batch loses its remaining viability.',
 'The new seeds are then collected and returned to storage, allowing the collection to be renewed rather than merely preserved unchanged.'
 ], 'scramble':[4, 0, 2, 1, 3],
 'reason':'Sentence 2 introduces seed storage; 4 limits its duration, and 3 describes the response. Sentence 5 explains how the replacement plants produce fresh seeds, which 1 then returns to storage.',
},
{
 'sentences': [
 'A cartographer drawing a world map on a flat sheet must choose how to represent a surface that is curved, so that distances and directions on the sheet can be interpreted by its users.',
 'No projection can preserve every property of that surface, so a map that maintains local angles will distort areas somewhere, even if the distortion is difficult for a casual reader to notice.',
 'On such a map, places near the poles can appear much larger relative to equatorial regions than they really are.',
 'The enlarged shapes are not evidence that the underlying countries have grown; they are a consequence of the choice of projection.'
 ], 'scramble':[2, 3, 1, 0],
 'reason':'Sentence 4 introduces the mapping problem; 3 describes a projection and its trade-off. The reference to such a map in 1 follows that description, and 2 explains the apparent enlargement in 1.',
},
{
 'sentences': [
 'At an archaeological site, an unusually dense scatter of pottery fragments might initially appear to mark the place where vessels were made, particularly if the fragments include several examples of the same distinctive shape.',
 'Yet the same pattern could result if broken vessels were carried there from several households and discarded together, creating a concentration without any pottery having been manufactured at that spot.',
 'To distinguish a workshop from a refuse deposit, archaeologists look for other traces, such as kilns, production waste or repeated signs of burning.',
 'The fragments remain important evidence, but their concentration becomes informative only when interpreted alongside those additional traces.'
 ], 'scramble':[1, 2, 0, 3],
 'reason':'Sentence 3 presents the initial explanation; 1 offers an alternative for the same scatter. Sentence 2 says how to distinguish them, and 4 refers back to its additional traces.',
},
],
12: [
{
 'sentences': [
 'Some migratory birds navigate partly by using the position of stars, a resource that changes as the night sky appears to turn around a point that remains almost fixed from the observer’s point of view.',
 'Experiments in planetariums have shown that young birds learn the centre of that rotation rather than relying on one particular star, whose position would be less useful if clouds obscured it on a given night.',
 'When researchers altered the artificial sky so that a different point seemed stationary, the birds oriented themselves around the new centre.',
 'This response suggests that the apparent pattern of rotation, not the identity of a single star, is an important navigational cue.'
 ], 'scramble':[3, 1, 0, 2],
 'reason':'Sentence 3 introduces stellar navigation; 2 describes the learning established in planetarium tests. Sentence 4 gives the altered-sky experiment, and 1 interprets the birds’ response to it.',
},
{
 'sentences': [
 'The first postage stamps allowed a sender to pay for a letter before it entered the postal system, rather than leaving the recipient to pay on delivery, an arrangement that had made the cost of sending a letter uncertain for its recipient.',
 'To prevent a stamp being used twice, postal workers marked it after it had served as proof of payment, usually by placing an inked mark across the stamp and onto the envelope beneath it.',
 'The marks often included the date and office where a letter entered the post, though their immediate purpose was to invalidate the stamp.',
 'That information later became valuable to collectors interested in where and when letters travelled, long after the original delivery had been completed.',
 'In this way a mark intended to invalidate a stamp acquired a second life as evidence of the journey on which it had been used.'
 ], 'scramble':[1, 4, 2, 0, 3],
 'reason':'Sentence 4 introduces the prepaid stamp and 1 explains why it was marked. Sentence 3 describes the information in the marks, which 5 says collectors later valued; 2 concludes with that second life.',
},
{
 'sentences': [
 'In a dense forest, little sunlight reaches the ground beneath a closed canopy of mature trees, whose overlapping crowns intercept much of the light arriving from above.',
 'When a large tree falls, the gap it leaves admits a pulse of light to seedlings that were previously shaded, changing the conditions on that small patch of ground much more quickly than in the forest around it.',
 'Some species grow rapidly in this opening, while others tolerate shade better and persist beneath the remaining canopy.',
 'The resulting patchwork shows why forest regeneration depends not just on the number of trees but also on changes in their arrangement.'
 ], 'scramble':[2, 1, 3, 0],
 'reason':'Sentence 4 sets the shaded conditions, and 2 describes the gap in that canopy. Sentence 1 refers to this opening and contrasts species, while 3 draws the broader conclusion.',
},
{
 'sentences': [
 'A ceramic vessel can reveal how it was used even when no written description of its owner survives, and the form of the vessel alone does not establish what it contained.',
 'Residues absorbed into the clay may preserve chemical traces of substances that the vessel once held, although the substances themselves may have disappeared many centuries before the excavation.',
 'Researchers compare those traces with known materials, but they must also consider contamination introduced during burial or excavation.',
 'A chemical match is consequently a clue to use rather than a complete history of the vessel on its own.'
 ], 'scramble':[3, 2, 0, 1],
 'reason':'Sentence 3 introduces evidence of use in a vessel; 4 names the residues, 2 describes both the comparison and a complication, and 1 qualifies what a chemical match can establish.',
},
{
 'sentences': [
 'When a language is first written down, its spelling system must represent sounds that speakers already distinguish in speech, even though those sounds need not correspond neatly to the letters of an existing alphabet.',
 'Over generations, pronunciation can change even when spellings remain relatively stable in printed books and official documents, which are often copied and read across communities that do not pronounce every word alike.',
 'A mismatch between spelling and current pronunciation may thus preserve evidence of an older way of speaking.',
 'The mismatch is not necessarily a mistake by present-day speakers, although it can make learning to spell more demanding.'
 ], 'scramble':[1, 0, 3, 2],
 'reason':'Sentence 2 establishes spelling as a representation of speech; 1 introduces change in pronunciation. Sentence 4 draws the consequence for the mismatch and 3 qualifies how that mismatch should be judged.',
},
]}
assert all(len(ITEMS[p]) == 5 for p in (11,12))

def printed(item):
 s = item['scramble']
 assert sorted(s)==list(range(len(s)))
 key=''.join(str(s.index(i)+1) for i in range(len(s)))
 assert key != ''.join(str(i+1) for i in range(len(s)))
 return [item['sentences'][i] for i in s],key
