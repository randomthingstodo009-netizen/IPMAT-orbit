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

# ---- sets 6-10. Same contract: the position in the CORRECT order of the
# sentence that cannot move, and the phrase inside it that reaches back.
LOCKS.update({
    (6, 1): (1, "Rent is therefore"),
    (6, 2): (1, "A height limit does not merely cap a roof"),
    (6, 3): (1, "The household that moves further out"),
    (6, 4): (1, "A square that nobody is paid to clean"),
    (6, 5): (1, "What changes is the price"),
    (6, 6): (1, "Drivers do not choose to go fast"),
    (6, 7): (1, "Policy that pleases the first group"),
    (6, 8): (1, "Water, security and credit"),
    (6, 9): (1, "A street map that showed every tree"),
    (6, 10): (1, "Pensions, debt service and contracts"),

    (7, 1): (1, "In a population where the condition is rare"),
    (7, 2): (1, "The injection, the white coat"),
    (7, 3): (1, "The individual prescription is therefore rational"),
    (7, 4): (1, "A name groups a patient with others"),
    (7, 5): (1, "The choice is a judgement"),
    (7, 6): (1, "The colleagues who send the difficult cases"),
    (7, 7): (1, "A symptom that a patient cannot name"),
    (7, 8): (1, "A large trial of the wrong outcome"),
    (7, 9): (1, "The person is the only instrument"),
    (7, 10): (1, "A patient who is admitted quickly leaves the queue"),

    (8, 1): (1, "A witness who lies can be cross-examined"),
    (8, 2): (1, "Most offences that reach a court"),
    (8, 3): (1, "The borrowing works while one person is responsible"),
    (8, 4): (1, "Twelve people who do not know the precedent"),
    (8, 5): (1, "Discretion is therefore not an exception"),
    (8, 6): (1, "The court is asked to believe the account"),
    (8, 7): (1, "A firm that is insured against the loss"),
    (8, 8): (1, "The value of that arrangement"),
    (8, 9): (1, "That is not an objection"),
    (8, 10): (1, "Expertise is the qualification"),

    (9, 1): (1, "Each actor's contribution is small enough"),
    (9, 2): (1, "A price that is low enough to be politically possible"),
    (9, 3): (1, "A reserve that is too small"),
    (9, 4): (1, "The damage comes from arriving without the predators"),
    (9, 5): (1, "A levee that protects a town"),
    (9, 6): (1, "The energy saved by reusing a material"),
    (9, 7): (1, "A plantation that replaces an old forest"),
    (9, 8): (1, "A population that falls below the number needed"),
    (9, 9): (1, "The public gives to the panda"),
    (9, 10): (1, "A city that grows while its storage stays fixed"),

    (10, 1): (1, "The two correlate"),
    (10, 2): (1, "That claim is true and it is also an admission"),
    (10, 3): (1, "The exercise after each section"),
    (10, 4): (1, "A question with one defensible answer"),
    (10, 5): (1, "The slowing down is a cost to the employer"),
    (10, 6): (1, "A child with both is practising"),
    (10, 7): (1, "Two more students add two more seats"),
    (10, 8): (1, "The table is nonetheless read as a verdict"),
    (10, 9): (1, "A student who has memorised the conjugation"),
    (10, 10): (1, "A child who has not slept"),
})
