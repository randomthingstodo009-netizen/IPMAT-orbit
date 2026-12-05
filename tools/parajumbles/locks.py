# -*- coding: utf-8 -*-
"""The mandatory adjacency in every item, stated explicitly.

Each entry is (set, question) -> (k, anchor) where k is the position in the
CORRECT order of the sentence that cannot be moved, and anchor is the word or
phrase inside it that reaches back. The probe checks that the anchor really is
in that sentence and that it does not also occur in the opening sentence, so
the lock cannot be aspirational.

This is the device the official 2026 explanations use -- Q86 3->1, Q89 3->4,
Q90 3->2 and 4->3 -- written down instead of inferred from a regex.
"""

LOCKS = {
    (1, 1): (2, "That is a stronger claim"),
    (1, 2): (1, "This is a real function"),
    (1, 3): (1, "It is better described"),
    (1, 4): (1, "The point is not"),
    (1, 5): (1, "What it warns about"),
    (1, 6): (2, "What remains testable"),
    (1, 7): (1, "It is better described"),
    (1, 8): (1, "That decision is social"),
    (1, 9): (1, "The two are different"),
    (1, 10): (3, "Reporting it without the chain"),

    (2, 1): (1, "The reason is not"),
    (2, 2): (1, "That defence requires"),
    (2, 3): (1, "The redesign is invisible"),
    (2, 4): (2, "The spiral that follows"),
    (2, 5): (3, "That silence is a feature"),
    (2, 6): (2, "The gap is therefore"),
    (2, 7): (1, "The argument is not"),
    (2, 8): (1, "This is not a defect"),
    (2, 9): (1, "Both properties are technological"),
    (2, 10): (3, "such debts"),

    (3, 1): (1, "This is not a failure of the editors"),
    (3, 2): (2, "The disagreement that follows"),
    (3, 3): (2, "The redundancy is therefore"),
    (3, 4): (2, "This is why the same document"),
    (3, 5): (2, "The choice of metaphor"),
    (3, 6): (2, "The function is therefore"),
    (3, 7): (2, "When the agreement slips"),
    (3, 8): (2, "This is why the same speech"),
    (3, 9): (2, "Absence from the record"),
    (3, 10): (1, "The two are not the same"),

    (4, 1): (2, "This is why the same technology"),
    (4, 2): (2, "The defence and the objection"),
    (4, 3): (3, "Framing privacy as secrecy"),
    (4, 4): (1, "The distinction matters"),
    (4, 5): (3, "This is why the arguments"),
    (4, 6): (1, "A message that cannot be read"),
    (4, 7): (1, "The distinction matters"),
    (4, 8): (1, "The manual assumes"),
    (4, 9): (2, "Maintenance is therefore"),
    (4, 10): (1, "This is why a technically inferior standard"),

    (5, 1): (1, "The selection is not random"),
    (5, 2): (2, "The document that lasts"),
    (5, 3): (2, "The rigidity that frustrates"),
    (5, 4): (1, "What a town chooses to commemorate"),
    (5, 5): (3, "This is an artefact"),
    (5, 6): (2, "those records"),
    (5, 7): (2, "This is why reform tends"),
    (5, 8): (1, "The answer is weak"),
    (5, 9): (1, "Categories are chosen"),
    (5, 10): (2, "The written law is therefore"),
}
