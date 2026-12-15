"""Authoring source: one original RC set for each VARC paper.

The full papers are generated and registered by build_sectionals.py.
Each tuple is (question, four options, zero-based key, verbatim evidence,
explanation). The evidence is a checkable anchor, not a substitute for editorial
judgment about whether a distractor is independently defensible.
"""

SETS = [
    {
        'id': 'varc11-rc-a',
        'title': 'The station notebook',
        'passage': '''The rain gauge outside the old station was read each morning by the stationmaster. He wrote the figure in a notebook, but his entries sometimes included a second line: a child had emptied the gauge, the wind had carried leaves into it, or the morning train had been late and he had read it an hour after the usual time. When the station closed, the notebook passed to a district office. Years later, a researcher entered its figures into a spreadsheet. The second lines did not become a column.

It is tempting to describe this as a contest between a careful local observer and a careless machine. That would be unfair to the researcher. The spreadsheet made it possible to compare decades that no reader could hold in memory and to detect a run of unusually dry months. Nor was the notebook innocent of selection: the stationmaster wrote down interruptions he happened to notice, not every circumstance that might have affected a reading.

The difficulty lay elsewhere. A number in the notebook had arrived accompanied by a small account of the conditions in which it had been obtained. In the spreadsheet it appeared beside numbers from other stations as an instance of the same thing. That resemblance was useful, but it was also an achievement: somebody had decided that the readings were sufficiently alike for the comparison being made. Once the entries were aligned, the decision itself became harder to see.

A later researcher might be interested in the timing of storms rather than in monthly totals. For that question, an entry made an hour late could matter even if it made little difference to the earlier comparison. The omission is therefore not simply a mistake with one fixed consequence: it can matter differently depending on the use to which the figures are put.

The answer is not to attach the entire notebook to every table. A comparison would become impossible to read, and most remarks would have no bearing on the question at hand. A better record would make the significant uncertainties retrievable and state the rule used to decide which remarks mattered. Such a record would not abolish judgement. It would allow someone asking a different question to discover where that judgement had been exercised.''',
        'questions': [
            ("Which statement best captures the author's central argument?",
             ["Comparable records are useful, but the judgements that make them comparable should remain traceable.", "Local notebooks are reliable because observers record every circumstance that affects a measurement.", "Spreadsheets should reproduce every note in a source document before any comparison can be trusted.", "Long-term rainfall comparisons are impossible unless every station follows exactly the same routine."], 0,
             "That resemblance was useful, but it was also an achievement",
             "The author accepts the comparison's value while asking that the decisions behind it remain accessible. The notebook is not complete; reproducing every note is explicitly rejected; and the passage does not demand identical routines."),
            ("The author mentions the dry months primarily to",
             ["illustrate a benefit of the spreadsheet despite lost context.", "establish a lasting decline in annual rainfall.", "prove that the stationmaster's informal notes were irrelevant to the analysis.", "suggest that the spreadsheet altered the rainfall figures taken from the notebook."], 0,
             "The spreadsheet made it possible to compare decades",
             "The dry-month pattern illustrates an advantage of the spreadsheet and prevents a simple local-versus-machine opposition. It establishes neither a long-term decline nor irrelevance of all notes, and no altered figure is alleged."),
            ("What does the author mean by calling the resemblance between entries 'an achievement'?",
             ["It depends partly on a decision to set aside some differences.", "It proves that the gauges give identical readings.", "It shows that each stationmaster was instructed to keep the same kind of notebook.", "It is a discovery that no information was lost when the notes were converted to figures."], 0,
             "somebody had decided that the readings were sufficiently alike",
             "The resemblance is produced in part by a comparability judgement, not merely found. The passage does not establish identical instruments or instructions, and it describes the omitted contextual lines."),
            ("Which proposal would the author be most likely to support?",
             ["Keep a summary and make key uncertainties and selection rules retrievable.", "Include every remark directly in each table.", "Discard all source notes once a numerical pattern has been verified across multiple decades.", "Let the original observer's annotations determine the meaning of every later comparison."], 0,
             "make the significant uncertainties retrievable and state the rule",
             "The proposed summary plus retrievable uncertainties states the remedy. Printing everything is rejected; discarding the notes repeats the loss; and the author recognises that later questions may require different judgements."),
            ("Which observation, if true, would most directly challenge the author's concern about the spreadsheet?",
             ["Omitted remarks and selection criteria were accessible to later users.", "The stationmaster noted interruptions separately.", "Researchers found a dry spell by comparing numbers from several stations over a long period.", "The notebook included occasional references to delays in the arrival of the morning train."], 0,
             "the decision itself became harder to see",
             "If all the omitted remarks and criteria were accessible, the particular concern about invisible context and decisions would be weakened. The other observations repeat features the account already allows or describes."),
            ("The author's treatment of the stationmaster's notebook is best described as",
             ["appreciative of its context but alert to the limits of what its observer recorded.", "dismissive of its figures because the observer lacked formal statistical training.", "certain that its handwritten annotations are more accurate than its numerical entries.", "nostalgic for a method that made long-term comparisons unnecessary."], 0,
             "the stationmaster wrote down interruptions he happened to notice",
             "The notebook supplies useful conditions, but its notes are selective. The passage neither questions the observer's training nor ranks handwritten notes above figures, and it values long-term comparison."),
        ],
    },
    {
        'id': 'varc12-rc-a',
        'title': 'The seed exchange',
        'passage': '''My uncle kept seeds in a tin whose compartments had once held sewing needles. Each packet bore a name and a year, though the names were not always the ones printed in the catalogue. One variety of bean was called the late bean because it survived a delay in planting; another had been renamed after the neighbour who gave it to him. At the annual seed exchange, visitors sometimes complained that these names made it difficult to know whether two packets held the same variety.

The catalogue solved part of that problem. Its names travelled more easily than my uncle's, and a visitor from another district could use one to find a description of the plant. But the catalogue did not say why my uncle saved the late bean after a year in which the rains had arrived well after planting was due. The local name did not identify the variety reliably across districts; it preserved a reason for keeping it here.

For a time I thought the two systems should be kept apart: catalogue names for comparison, family names for conversation. At an exchange I watched a grower ask why a packet labelled with the catalogue name had also been marked 'late'. The answer led her to ask not just what the bean was called, but how it had behaved in a particular season. Without the catalogue name she might never have connected the packet to a description she knew; without the other word she might not have asked the question.

The exchange organisers had considered issuing a single label for every packet, with no room for another name. That would have made the tables easier to arrange, especially when people arrived with varieties the organisers had never seen. But a label can be orderly without being complete. The grower might have found the bean in the catalogue and still missed the conversation about the late rains. Conversely, a shelf of local names alone could leave her unable to connect the packet with any description from her own district. The difficulty was not that one kind of name was useless; it was that neither performed both tasks.

Neither name tells a grower what will happen next year. The late planting was one season, in one place, and my uncle had not run a controlled trial. Yet treating the local word as mere confusion would discard the question it makes possible. The difficulty is to connect names that serve different purposes without allowing either to do work for which it was not made.''',
        'questions': [
            ("The passage primarily argues that",
             ["standard and local names can complement each other within limits.", "a local name always identifies a variety better.", "catalogue descriptions should be replaced by personal accounts of a single harvest.", "a variety that survives one delayed planting can be expected to do so every year."], 0,
             "connect names that serve different purposes without allowing either to do work for which it was not made",
             "The final distinction joins complementary functions to caution about their limits. The author denies reliable identification by local name across districts and warns against predicting from one season; replacement of catalogues is not proposed."),
            ("Why does the author describe the visitors' complaint in the first paragraph?",
             ["To introduce a genuine identification problem that catalogue names can partly address.", "To establish that the uncle deliberately mislabelled the packets offered for exchange.", "To prove that all catalogues use names known to every visitor at the exchange.", "To show that the visitors were uninterested in how the beans had been grown."], 0,
             "these names made it difficult to know whether two packets held the same variety",
             "The complaint is real, and the next paragraph credits catalogues with easing comparison. The passage alleges no deliberate deception, universal knowledge, or visitor indifference."),
            ("In the exchange described in the third paragraph, the local word 'late' chiefly",
             ["prompted a question about that season's planting.", "proved the variety was absent from the catalogue.", "established that the bean had been tested successfully in several districts.", "allowed the visitor to identify the plant without using the catalogue name."], 0,
             "The answer led her to ask not just what the bean was called, but how it had behaved in a particular season.",
             "The local word prompted a question about one season. The catalogue name is what connected the packet to a known description; neither multi-district testing nor absence from the catalogue is established."),
            ("Which inference about the author's earlier view is best supported?",
             ["It separated the functions of the two names too sharply.", "It called for removing all local names.", "It assumed that catalogue names contained complete records of each harvest.", "It treated one delayed planting as a controlled experiment in drought resistance."], 0,
             "For a time I thought the two systems should be kept apart",
             "The exchange shows the two naming systems working together, revising the earlier separation. The earlier view does not require removing local names, assuming complete catalogues or treating the season as a controlled test."),
            ("Which finding would most weaken the claim that the two labels together helped the visiting grower?",
             ["The grower asked about the season before seeing either label.", "The grower knew the catalogue but not the uncle.", "Other visitors used the catalogue name to compare packets from different districts.", "The uncle had given another bean a name based on the neighbour who supplied it."], 0,
             "Without the catalogue name she might never have connected the packet to a description she knew",
             "If the question preceded exposure to both labels, their claimed role in prompting that question is weakened. The other facts are compatible with the narrative or repeat it; they do not undo the suggested contribution of the labels."),
            ("Why does the author stress that the uncle had not run a controlled trial?",
             ["To limit the conclusion that can be drawn from the bean's performance in one season.", "To show that an uncontrolled observation cannot usefully prompt any further inquiry.", "To argue that gardeners should stop exchanging seeds without laboratory certification.", "To establish that the catalogue's description of the variety must have been incorrect."], 0,
             "Neither name tells a grower what will happen next year",
             "The qualification prevents an inference from one observation to a reliable prediction. The next sentence expressly preserves the observation's value as a prompt; the passage recommends neither certification nor rejection of the catalogue."),
        ],
    },
]
