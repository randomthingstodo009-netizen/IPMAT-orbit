#!/usr/bin/env python3
"""Build the original, single-paper CAT-pattern mock in the public mock bank.

All question wording and data in this file are newly authored. This is practice,
not an official CAT paper and not a CAT previous-year paper.
Run: python3 tools/build_cat_mock01.py [--check]
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / 'src/mock-data.js'
PREFIX = 'window.ORBIT_MOCK_DATA = '
PAPER_ID = 'cat-original-01'
BANK = {}
SECTIONS = {k: [] for k in ('varc', 'dilr', 'qa')}
COUNTS = {k: 0 for k in SECTIONS}


def add(section, topic, prompt, explanation, *, options=None, answer=None,
        answer_text=None, passage=None, figures=None):
    COUNTS[section] += 1
    qid = f"cat-mock01-{section}-{COUNTS[section]:02d}"
    item = {
        'id': qid,
        'section': {'varc': 'VARC', 'dilr': 'DILR', 'qa': 'QA'}[section],
        'topic': topic,
        'difficulty': 'CAT-style original practice',
        'qtype': 'mcq' if options is not None else 'sa',
        'prompt': prompt,
        'explanation': explanation,
        'tags': [topic],
    }
    if options is not None:
        item.update(options=options, answer=answer)
    else:
        item['answerText'] = str(answer_text)
    if passage:
        item['passage'] = passage
    if figures:
        item['figures'] = figures
    BANK[qid] = item
    SECTIONS[section].append(qid)
    return qid


# ----------------------------- VARC: RC (16) -----------------------------
RC1 = """A city library may report that a redesign succeeded because daily visits rose. The number is useful, but it does not settle what the redesign was for. A quiet room that lets a student work for three hours can produce one entry in the count; a noisy event can produce hundreds. If the aim is access, counting visits may be informative. If the aim is sustained study, the same count is a poor proxy.

The problem is not that measurement is futile. It is that a measure can become a target. Once a branch is judged by footfall, staff have reason to schedule activities that bring people through the door, even if those activities crowd out the quieter use that some residents need. The resulting figures are not fabricated; they are partly produced by the incentives attached to them.

A better evaluation would combine several kinds of evidence: visits, repeat use, access by neighbourhood, and whether users can find a place suited to their purpose. No single indicator can represent every public value. The practical task is to keep the indicator answerable to the purpose, rather than allowing the indicator to replace it.

That also means asking whose activity the count can see. A student who uses a branch for reliable internet access may remain for hours without borrowing a book; someone who finds every seat occupied may leave without appearing in the total at all. A single entry can therefore flatten distinct experiences of access into the same event, while some failures of access generate no entry. Managers cannot solve this by discovering a universally correct number, because quiet study, public events and digital access are not interchangeable outcomes. They can, however, state which purpose an indicator informs and what it leaves out. A group of measures is useful not because it removes judgement, but because it makes the choices behind judgement easier to inspect."""
add('varc','Reading Comprehension',
    'The passage is primarily concerned with the claim that',
    'The author accepts that footfall is useful for some aims but argues that it is not a universal proxy and can distort activity when made a target.',
    options=['measures should be abandoned whenever they influence behaviour.', 'an indicator is useful only when interpreted in relation to the purpose it is meant to serve.', 'library events are less valuable than quiet study.', 'repeat use is the only reliable measure of public value.'], answer=1, passage=RC1)
add('varc','Reading Comprehension',
    'Why might a long study visit count as only one entry in the library’s daily figures?',
    'The entry system records a visit, not its duration; a prolonged study session therefore contributes only one to the footfall total.',
    options=['The library records only the first visit by each resident in a month.', 'A long visit is excluded from the count once the user enters a quiet room.', 'The measure counts entries rather than the duration or purpose of each visit.', 'The author assumes that study visits do not require library access.'], answer=2, passage=RC1)
add('varc','Reading Comprehension',
    'The passage suggests that figures produced under an incentive are',
    'The figures can be factually correct while reflecting activity shaped by the incentive; the author distinguishes this from fabrication.',
    options=['necessarily falsified by the staff who report them.', 'accurate records that may nevertheless reflect the behaviour encouraged by the target.', 'useless unless every visitor is interviewed.', 'proof that the stated public aim has been achieved.'], answer=1, passage=RC1)
add('varc','Reading Comprehension',
    'Which evaluation plan best follows the author’s recommendation?',
    'A mix of evidence tied to several stated purposes is recommended; a single target would repeat the problem identified in the passage.',
    options=['Rank branches solely by the number of event attendees.', 'Replace all numerical measures with staff impressions.', 'Use several indicators and explain which public purpose each one is intended to illuminate.', 'Reward the branch with the highest number of entries, regardless of its services.'], answer=2, passage=RC1)

RC2 = """When an old building is repaired, the visible result can suggest that the past has been made whole. Yet restoration is not a return to an untouched original. Materials have aged, records are incomplete, and later repairs may themselves have become part of the building’s history. A restorer must decide which moment to make legible, and that decision is interpretive even when it is guided by evidence.

One response is to make every new intervention look old. This can produce visual harmony, but it also makes it difficult for a future conservator to tell which material is original and which was added last year. Another response is to make every repair conspicuously modern. That protects the record of intervention, though it can make the building read as a collection of repairs rather than as a place with a continuous life.

The more defensible approach is often neither invisibility nor spectacle. A repair can respect the building’s visual coherence while remaining identifiable on close inspection and documented for later workers. Reversibility matters too: where possible, a future conservator should be able to remove the new work without damaging what it covers. The goal is not to eliminate judgement, but to leave enough evidence for others to examine it.

This is why a record of materials and methods belongs beside the finished surface. A repair may be sound in the present and still create a problem if it traps moisture, hides a crack or prevents access to an older joint. Such consequences may not be visible on opening day; they become apparent only after seasons of use. A conservator who records the reason for choosing one treatment over another gives a later worker something more useful than a photograph of the result: a basis for deciding whether the treatment still makes sense. The record does not guarantee that the choice was right. It allows the choice to remain revisable without making every new repair an act of guesswork."""
add('varc','Reading Comprehension',
    'The author’s position on restoration is best described as',
    'The passage rejects both invisible imitation and conspicuous display as universal answers, preferring legible, documented and preferably reversible intervention.',
    options=['every new repair should be indistinguishable from the original.', 'all modern materials should remain visibly separate from old structures.', 'interventions should balance visual coherence with evidence that lets later observers identify and assess them.', 'restoration should stop whenever records are incomplete.'], answer=2, passage=RC2)
add('varc','Reading Comprehension',
    'What is the chief risk of making every intervention look old?',
    'Visual imitation can obscure which material is original and which was newly introduced, weakening the historical record.',
    options=['It prevents the building from being used by visitors.', 'It can conceal the distinction between historic fabric and recent repair.', 'It makes future repairs necessarily irreversible.', 'It requires restorers to ignore all documentary evidence.'], answer=1, passage=RC2)
add('varc','Reading Comprehension',
    'Why does the author mention reversibility?',
    'Reversibility preserves future options and reduces the risk that a present intervention will damage the material it covers.',
    options=['To argue that every repair should be temporary.', 'To show that a future worker should be able to remove new work without harming older material.', 'To claim that original materials can always be recovered.', 'To distinguish visual harmony from structural safety.'], answer=1, passage=RC2)
add('varc','Reading Comprehension',
    'Which assumption underlies the final sentence?',
    'The author assumes that future conservators benefit when present interventions leave evidence and records that permit scrutiny.',
    options=['Later conservators will agree with every present decision.', 'A building has only one historically meaningful moment.', 'Preserving evidence of judgement is more realistic than pretending judgement can be avoided.', 'Documentation can replace the need for physical conservation.'], answer=2, passage=RC2)

RC3 = """A map of city temperatures can look authoritative because it covers every block in a smooth gradient. But the measurements beneath it may come from a handful of sensors, each placed at a particular height and near a particular surface. The blank spaces between sensors are filled by an interpolation rule. The map therefore combines observations with a model of how temperature is expected to vary between them.

This does not make the map deceptive. Interpolation is often necessary: a city cannot place a sensor on every rooftop, pavement and courtyard. The trouble begins when the smoothness of the display is mistaken for equal certainty everywhere. A shaded lane and a sunlit plaza may be close on the map but differ in ways the sensor network cannot resolve.

The map is most useful when it shows both the estimated pattern and the limits of the estimate. Those limits can guide the next measurement. If residents report repeated heat in a location the map renders cool, the discrepancy is not merely an annoyance to be smoothed away; it may identify where the network should be changed. A model earns trust not by hiding its gaps but by making them available for testing.

This distinction matters when maps guide public spending. If a department uses the coloured surface to choose where to plant trees, a location rendered cool may receive less attention even though it has no sensor nearby. The display then influences decisions in precisely the places where its evidence is thinnest. Showing sensor locations, uncertainty ranges or areas of extrapolation would not make the map less useful; it would tell a reader when to treat a pattern as a hypothesis rather than a direct observation. The next measurement can be placed where it is most likely to change a decision. In that sense, uncertainty is not merely a warning printed beside the result. It is information about what the city should learn next."""
add('varc','Reading Comprehension',
    'The central point of the passage is that a model-based map',
    'The author values interpolation but argues for making uncertainty visible and using discrepancies to improve measurement.',
    options=['is unreliable because it includes estimates between sensors.', 'should display estimates and their limits so users can interpret and test it.', 'becomes accurate once every block is assigned a colour.', 'should replace residents’ reports with sensor readings.'], answer=1, passage=RC3)
add('varc','Reading Comprehension',
    'The smooth gradient can mislead viewers because they may infer that',
    'Visual continuity can be mistaken for uniform evidentiary support even though sensor coverage is uneven.',
    options=['the city has measured every surface directly.', 'the interpolation rule was selected by residents.', 'all locations are equally certain despite uneven measurements.', 'temperature cannot vary within a block.'], answer=2, passage=RC3)
add('varc','Reading Comprehension',
    'A resident report that conflicts with the map should, according to the author,',
    'A discrepancy can reveal where the sensor network or model should be tested and adjusted.',
    options=['be discarded because local perception is subjective.', 'be used as a reason to investigate a gap in the measurement network.', 'force the whole map to be rejected immediately.', 'be averaged into the nearest sensor reading without review.'], answer=1, passage=RC3)
add('varc','Reading Comprehension',
    'Which is most consistent with the author’s view of trust in models?',
    'Trust grows when limits are disclosed and exposed to testing, not when gaps are concealed.',
    options=['A model is trustworthy when it never shows uncertainty.', 'A model can be useful while remaining open to revision.', 'Only direct observation can produce any useful knowledge.', 'The most detailed display is necessarily the most accurate.'], answer=1, passage=RC3)

RC4 = """A scientific consensus is sometimes described as though it were a vote: a large majority of researchers believes a proposition, and the count settles the matter. But consensus is not valuable merely because many people agree. It matters when agreement arises from methods that allow claims to be challenged, evidence to be checked, and explanations to survive attempts at failure.

That process does not make scientific conclusions permanent. New instruments can expose a pattern that earlier measurements could not detect; a theory that worked within one range may fail outside it. Revisability is therefore not the opposite of reliability. A conclusion can be dependable for the questions it has been tested against while remaining provisional beyond them.

The public often asks science for a single answer, especially when decisions are urgent. Researchers can sometimes provide one. At other times, the most responsible answer is a range, with an account of what is known, what remains uncertain, and what observation would change the conclusion. This is not an evasion. It is a way of making the boundary between evidence and inference visible enough for others to reason with.

There is still a communication problem. A range can be quoted as though its midpoint were a hidden prediction, and a caveat can be dropped when a finding moves from a technical report to a headline. Researchers cannot control every later use, but they can say what the range depends on and identify which observations would narrow or shift it. Decision-makers, in turn, must distinguish uncertainty about the size of an effect from uncertainty about whether the effect exists at all. Treating both as the same kind of doubt can make a strong but imprecise finding sound as weak as no evidence. Clear limits do not settle a policy choice; they make the evidence relevant to that choice more honestly."""
add('varc','Reading Comprehension',
    'The author argues that scientific consensus is valuable chiefly because',
    'Agreement matters when produced through open challenge, checking and testing, not simply through a head count.',
    options=['a majority is always more accurate than a minority.', 'it results from methods that expose claims to criticism and evidence.', 'it prevents later theories from changing.', 'it gives the public a single answer in every situation.'], answer=1, passage=RC4)
add('varc','Reading Comprehension',
    'In the passage, revisability is compatible with reliability because',
    'A conclusion may be dependable within the tested range while remaining provisional beyond that range.',
    options=['scientific conclusions are never used in decisions.', 'a conclusion may be reliable for tested questions without being universal or permanent.', 'new instruments usually confirm old theories exactly.', 'reliable claims do not need to be tested.'], answer=1, passage=RC4)
add('varc','Reading Comprehension',
    'Why might a range be more responsible than one answer?',
    'A range can communicate what is established and where uncertainty remains, while identifying what evidence could change the conclusion.',
    options=['It avoids making any claim that could be challenged.', 'It distinguishes established knowledge from uncertainty and inference.', 'It ensures that no decision is made under pressure.', 'It transfers scientific responsibility to the public.'], answer=1, passage=RC4)
add('varc','Reading Comprehension',
    'The passage treats an uncertainty statement as',
    'The author explicitly says that setting out uncertainty and possible revision is not evasion; it makes evidentiary boundaries usable.',
    options=['an admission that research has failed.', 'a substitute for gathering further evidence.', 'a transparent account of the limits of current evidence.', 'a reason to disregard expert judgement.'], answer=2, passage=RC4)

# -------------------------- VARC: Verbal (8) -----------------------------
add('varc','Para Summary',
    'Choose the option that best summarises the paragraph. A city replaces diesel buses with electric ones and reports lower emissions at the tailpipe. The change clearly improves local air, but the climate benefit depends on how electricity is generated and how batteries are produced and retired. Comparing only what leaves the vehicle ignores these stages; comparing the full life cycle gives a fairer account without denying the value of cleaner streets.',
    'The paragraph distinguishes local tailpipe benefits from total climate impact and recommends life-cycle comparison rather than a narrow vehicle-only measure.',
    options=['Electric buses have no environmental benefit because battery production creates emissions.', 'Electric buses can improve local air, while their overall climate advantage must be assessed across production, electricity and disposal.', 'Diesel buses should remain in use until every power station is renewable.', 'Tailpipe emissions are the only reliable way to compare public transport.'], answer=1)
add('varc','Para Summary',
    'Choose the option that best summarises the paragraph. A recommendation system learns from the choices people make, then presents similar choices more often. Its apparent popularity can therefore be partly self-confirming: items shown less often receive fewer opportunities to be chosen. The system is not simply reflecting preference; by deciding what is visible, it also helps form the evidence from which future preference is inferred.',
    'The system both responds to recorded choices and shapes later evidence by controlling visibility, creating a feedback loop.',
    options=['Recommendations are accurate because users freely choose every item shown to them.', 'A system that learns from choices can influence future choices by controlling exposure, so its data are not a neutral record of preference.', 'Users should avoid all personalised services because they suppress choice.', 'The popularity of an item proves that the recommendation system has no effect.'], answer=1)
add('varc','Odd Sentence Out',
    'Four sentences discuss the same idea. Identify the sentence that does not fit the paragraph. (1) A good field notebook records not only a measurement but also the conditions under which it was taken. (2) Wind, instrument height and nearby surfaces can alter a reading. (3) A second observer should be able to understand what was done without relying on the first observer’s memory. (4) Many laboratories now store their equipment in cabinets with coded locks.',
    'Sentences 1–3 concern the information needed to interpret and reproduce field measurements. Sentence 4 is about equipment security and does not continue that line.',
    options=['1','2','3','4'], answer=3)
add('varc','Odd Sentence Out',
    'Four sentences discuss the same idea. Identify the sentence that does not fit the paragraph. (1) A queue is often treated as wasted time because no visible work is being done. (2) Yet the order of a queue can determine who receives a scarce service first. (3) Designers therefore study waiting patterns as part of how a service allocates access. (4) The earliest mechanical clocks were powered by falling weights.',
    'Sentences 1–3 form a coherent argument about queues and allocation. Sentence 4 changes topic to the history of clocks.',
    options=['1','2','3','4'], answer=3)
add('varc','Para Jumbles',
    'Arrange the four sentences into a coherent paragraph and enter the four-digit sequence of sentence numbers. A. The resulting archive can look complete even when some voices were never captured. B. A platform’s search ranking decides which traces become visible. C. What appears to be a full record is therefore partly a history of selection. D. Those rules can change while the underlying posts remain the same.',
    'B introduces the ranking rules; D refers to those rules; A identifies the less visible consequence of their change; C draws the conclusion. The order is B-D-A-C, or 2413.',
    answer_text='2413')
add('varc','Para Jumbles',
    'Arrange the four sentences into a coherent paragraph and enter the four-digit sequence of sentence numbers. A. Only then can a comparison separate real change from a change in coverage. B. A survey repeated each year may seem to provide a direct trend. C. But the population sampled can shift as new households enter the frame. D. Analysts therefore need to record who was eligible and who actually responded.',
    'B introduces the repeated survey; C qualifies the apparent trend; D gives the needed record; A concludes why that information matters. The order is B-C-D-A, or 2341.',
    answer_text='2341')
add('varc','Para Jumbles',
    'Arrange the four sentences into a coherent paragraph and enter the four-digit sequence of sentence numbers. A. Its failures at the edges can reveal which assumptions carry the prediction. B. A scientific model is often praised for its predictive range. C. The boundary is not a defect to erase but evidence about the conditions under which the rule works. D. That praise is most useful when the assumptions are stated alongside it.',
    'B introduces the model’s range; D qualifies the praise; A turns attention to edge failures; C interprets the boundary. The order is B-D-A-C, or 2413.',
    answer_text='2413')
add('varc','Para Jumbles',
    'Arrange the four sentences into a coherent paragraph and enter the four-digit sequence of sentence numbers. A. A pilot can establish whether a process is workable in one setting. B. It cannot, by itself, show that the process will work everywhere. C. That broader claim requires evidence about how the setting differs from others. D. The distinction matters because scaling is often treated as a larger version of the pilot.',
    'A states what a pilot establishes; B limits that inference; C specifies what the broader inference needs; D explains why the distinction matters. The order is A-B-C-D, or 1234.',
    answer_text='1234')

# ----------------------------- DILR (22) -------------------------------
S1 = """Five presentations A, B, C, D and E are placed in positions 1 through 5. The rules are: A is before C; B is immediately followed by E; D is neither first nor last; and E is before C."""
add('dilr','Arrangements', 'Which presentation must be in position 5?',
    'Because B is immediately before E and E is before C, C must occur after E. The four valid orders all end in C.',
    options=['A','B','D','C'], answer=3, passage=S1)
add('dilr','Arrangements', 'If D is in position 2, who is in position 3?',
    'With D in position 2, A cannot precede C if placed at 3 while C must be last; B-E must occupy positions 3-4, giving A-D-B-E-C.',
    options=['A','B','E','C'], answer=1, passage=S1)
add('dilr','Arrangements', 'Which presentation could be in position 1?',
    'A occurs first in ABEDC and ADBEC; B occurs first in BEADC and BEDAC. Of the listed choices, only A can be first.',
    options=['D','A','C','E'], answer=1, passage=S1)
add('dilr','Arrangements', 'If A is in position 1 and E is in position 4, what must be in position 5?',
    'With E fourth, B must be third; A is first, and D cannot be first or last, so D is second and C must be fifth.',
    options=['A','B','D','C'], answer=3, passage=S1)
add('dilr','Arrangements', 'How many complete orders satisfy all four rules?',
    'The valid orders are ABEDC, ADBEC, BEADC and BEDAC, giving four arrangements.',
    answer_text='4', passage=S1)

S2 = """Four branches reported sales (in ₹ lakh) in four half-years. The columns are 2024 H1, 2024 H2, 2025 H1 and 2025 H2.\n\nBranch | 2024 H1 | 2024 H2 | 2025 H1 | 2025 H2\nA | 30 | 36 | 36 | 42\nB | 30 | 36 | 45 | 45\nC | 36 | 30 | 42 | 48\nD | 30 | 24 | 27 | 36"""
FIG_S2 = [{
    'kind': 'data-table',
    'origin': 'original CAT-style practice data',
    'caption': 'Branch sales by half-year (₹ lakh)',
    'spec': {
        'columns': ['Branch', '2024 H1', '2024 H2', '2025 H1', '2025 H2'],
        'rows': [['A', '30', '36', '36', '42'], ['B', '30', '36', '45', '45'],
                 ['C', '36', '30', '42', '48'], ['D', '30', '24', '27', '36']],
        'caption': 'Branch sales by half-year (₹ lakh)',
        'alt': 'Table of branch sales in lakh rupees for the first and second half of 2024 and 2025.'
    }
}]
add('dilr','Data Interpretation', 'What were the four branches’ combined sales in 2025?',
    '2025 total = (36+45+42+27) + (42+45+48+36) = 150+171 = ₹321 lakh.',
    answer_text='321', passage=S2, figures=FIG_S2)
add('dilr','Data Interpretation', 'By what percentage did branch B’s H1 sales rise from 2024 to 2025?',
    'Branch B rose from 30 to 45, an increase of 15 on a base of 30: 15/30 × 100 = 50%.',
    options=['40%','45%','50%','60%'], answer=2, passage=S2, figures=FIG_S2)
add('dilr','Data Interpretation', 'What is the ratio of branch A’s total 2025 sales to branch D’s total 2025 sales?',
    'A totalled 36+42=78; D totalled 27+36=63. Dividing both by 3 gives 26:21.',
    options=['13:10','26:21','6:5','7:6'], answer=1, passage=S2, figures=FIG_S2)
add('dilr','Data Interpretation', 'By how many lakh did branch C’s annual sales increase from 2024 to 2025?',
    'C sold 36+30=66 in 2024 and 42+48=90 in 2025; the increase was 24 lakh.',
    answer_text='24', passage=S2, figures=FIG_S2)
add('dilr','Data Interpretation', 'Which pair of branches tied for the greatest percentage increase in annual sales from 2024 to 2025?',
    'B rose from 66 to 90 and C from 66 to 90; each gained 24/66. A rose from 66 to 78 and D from 54 to 63; both percentage gains are smaller than B’s and C’s.',
    options=['A and D','A and B','B and C','C and D'], answer=2, passage=S2, figures=FIG_S2)

S3 = """Six researchers P, Q, R, S, T and U are placed in positions 1 through 6. The rules are: P is before R; Q is immediately before S; T is neither first nor last; U is before Q; and R is before T."""
add('dilr','Arrangements', 'How many complete orders satisfy the rules?',
    'Enumerating the constraints gives PRTUQS, PRUTQS, PURTQS and UPRTQS: four orders.',
    options=['2','3','4','5'], answer=2, passage=S3)
add('dilr','Arrangements', 'Who must be in position 6?',
    'Q is immediately followed by S and U is before Q; in every valid order S is last.',
    options=['Q','S','T','R'], answer=1, passage=S3)
add('dilr','Arrangements', 'Which researcher could be first?',
    'The valid orders begin with P in three cases and U in one. Among the choices, P is the only possible first researcher.',
    options=['Q','T','P','S'], answer=2, passage=S3)
add('dilr','Arrangements', 'If U is in position 1, what is P’s position?',
    'The only valid order beginning with U is UPRTQS, so P is in position 2.',
    answer_text='2', passage=S3)
add('dilr','Arrangements', 'Which pair is always consecutive, with the first named immediately before the second?',
    'The rule itself requires Q immediately before S in every valid order.',
    options=['P and R','Q and S','R and T','U and Q'], answer=1, passage=S3)
add('dilr','Arrangements', 'Which relation must hold in every valid order?',
    'R is before T by an explicit rule. The other listed relations are not required in every valid arrangement.',
    options=['P is immediately before R.','U is before P.','R is before T.','T is before Q.'], answer=2, passage=S3)

S4 = """Four teams A, B, C and D each play every other team once. Each match result is shown as goals by the first named team – goals by the second named team. A win earns 3 points, a draw 1 point to each team, and a loss 0.\n\nA–B: 2–1\nA–C: 1–1\nA–D: 0–1\nB–C: 3–0\nB–D: 2–2\nC–D: 1–0"""
FIG_S4 = [{
    'kind': 'data-table',
    'origin': 'original CAT-style practice data',
    'caption': 'Round-robin match results',
    'spec': {
        'columns': ['Match', 'Score'],
        'rows': [['A–B', '2–1'], ['A–C', '1–1'], ['A–D', '0–1'],
                 ['B–C', '3–0'], ['B–D', '2–2'], ['C–D', '1–0']],
        'caption': 'Round-robin match results',
        'alt': 'Table listing the scores in all six matches among teams A, B, C and D.'
    }
}]
add('dilr','Data Interpretation', 'What is team B’s goal difference?',
    'B scored 1+3+2=6 and conceded 2+0+2=4, so its goal difference is +2.',
    answer_text='2', passage=S4, figures=FIG_S4)
add('dilr','Data Interpretation', 'How many goals were scored across all six matches?',
    'The match totals are 3, 2, 1, 3, 4 and 1; together they sum to 14.',
    answer_text='14', passage=S4, figures=FIG_S4)
add('dilr','Data Interpretation', 'How many matches had at least three goals in total?',
    'A–B had 3, B–C had 3, and B–D had 4 goals. The other three matches had fewer than 3.',
    options=['2','3','4','5'], answer=1, passage=S4, figures=FIG_S4)
add('dilr','Data Interpretation', 'How many matches ended in a draw?',
    'A–C (1–1) and B–D (2–2) were the two draws.',
    options=['1','2','3','4'], answer=1, passage=S4, figures=FIG_S4)
add('dilr','Data Interpretation', 'Which team scored the most goals?',
    'B scored 6 goals; A and D scored 3 each, while C scored 2.',
    options=['A','B','C','D'], answer=1, passage=S4, figures=FIG_S4)
add('dilr','Data Interpretation', 'Against which team did B score its highest number of goals?',
    'B scored 3 against C, compared with 1 against A and 2 against D.',
    options=['A','C','D','B scored equally against all three'], answer=1, passage=S4, figures=FIG_S4)

# ----------------------------- QA (22) ---------------------------------
add('qa','Arithmetic', 'A price is increased by 20% and then reduced by 25%. The final price is ₹540. What was the original price?',
    'The net multiplier is 1.20 × 0.75 = 0.90. Thus 0.9x=540 and x=₹600.',
    options=['₹580','₹600','₹640','₹675'], answer=1)
add('qa','Time and Work', 'A can finish a job in 12 days and B in 18 days. What fraction of the job do they complete together in 3 days?',
    'Their daily rate is 1/12+1/18=5/36. In three days they complete 15/36=5/12.',
    options=['1/3','5/12','7/18','1/2'], answer=1)
add('qa','Mixtures', 'A 30% solution and a 50% solution are mixed to obtain a 38% solution. What is the ratio of the 30% solution to the 50% solution?',
    'Alligation gives (50−38):(38−30)=12:8=3:2.',
    options=['2:3','3:2','4:3','5:3'], answer=1)
add('qa','Geometry', 'A chord of a circle of radius 13 cm is 10 cm long. What is the perpendicular distance from the centre to the chord?',
    'The perpendicular bisects the chord. Its half is 5 cm, so distance = √(13²−5²)=√144=12 cm.',
    options=['10 cm','11 cm','12 cm','13 cm'], answer=2)
add('qa','Algebra', 'The roots of x²−7x+10=0 are r and s. What is 1/r + 1/s?',
    'r+s=7 and rs=10, so 1/r+1/s=(r+s)/(rs)=7/10.',
    options=['7/10','10/7','3/10','1'], answer=0)
add('qa','Sequences', 'A sequence begins 3, 7, 15, 31, …, with each term twice the previous term plus 1. What is its eighth term?',
    'Adding 1 to each term gives 4, 8, 16, 32, …; the eighth term is 2⁹−1=511.',
    options=['255','383','511','1023'], answer=2)
add('qa','Combinatorics', 'How many three-letter selections can be made from A, B, C, D, E, F, G, H if no two selected letters are consecutive in the alphabet?',
    'For choosing 3 nonconsecutive positions from 8, transform positions i₁<i₂<i₃ with gaps by subtracting 0,1,2. This is choosing 3 positions from 6: C(6,3)=20.',
    options=['16','18','20','24'], answer=2)
add('qa','Logarithms', 'For x>2, log₂x + log₂(x−2)=3. What is the admissible value of x?',
    'Combine logs: log₂[x(x−2)]=3, so x²−2x−8=0. Roots are 4 and −2; only x=4 satisfies x>2.',
    options=['3','4','5','8'], answer=1)
add('qa','Probability', 'A bag contains 4 red, 3 blue and 2 green balls. Two balls are drawn without replacement. What is the probability that they have the same colour?',
    'Favourable pairs = C(4,2)+C(3,2)+C(2,2)=10. Total pairs=C(9,2)=36, giving 5/18.',
    options=['1/4','5/18','1/3','7/18'], answer=1)
add('qa','Number System', 'How many integers from 1 to 100 are divisible by exactly one of 6 and 10?',
    'There are 16 multiples of 6, 10 of 10 and 3 of both (multiples of 30). Exactly one =16+10−2×3=20.',
    options=['17','20','23','26'], answer=1)
add('qa','Geometry', 'A rectangular plot has perimeter 34 cm and length 5 cm greater than width. What is its area in square centimetres?',
    'L+W=17 and L−W=5, so L=11 and W=6. Area=66 cm².',
    options=['60 cm²','63 cm²','66 cm²','72 cm²'], answer=2)
add('qa','Speed, Time and Distance', 'A boat travels at 15 km/h in still water while the current flows at 3 km/h. Assuming both speeds remain constant, how many hours does the boat need to travel 72 km downstream?',
    'Downstream speed is 15+3=18 km/h; time=72/18=4 hours.',
    options=['3 h','4 h','4.5 h','6 h'], answer=1)
add('qa','Algebra', 'If x is a root of x²−4x+1=0, what is x²+1/x²?',
    'Divide by x: x+1/x=4. Squaring gives x²+2+1/x²=16, so the required value is 14.',
    options=['12','14','16','18'], answer=1)
add('qa','Averages', 'The average of five numbers is 18. If 10 is replaced by x, the average becomes 20. What is x?',
    'The total rises from 90 to 100, so x−10=10 and x=20.',
    options=['18','20','22','24'], answer=1)
add('qa','Number System', 'Three consecutive positive integers have a sum of squares equal to 365. What is the middle integer?',
    'Let them be n−1,n,n+1. Their squares sum to 3n²+2=365, so n²=121 and n=11.',
    answer_text='11')
add('qa','Time and Work', 'A pipe fills a tank in 6 hours while a leak empties a full tank in 9 hours. If both are open, how many hours are needed to fill an empty tank?',
    'Net rate =1/6−1/9=1/18 of the tank per hour, so the time is 18 hours.',
    answer_text='18')
add('qa','Sequences', 'An arithmetic progression has first term 3 and common difference 2. How many terms have a sum of 224?',
    'Sₙ=n/2[6+2(n−1)]=n(n+2). Solving n²+2n−224=0 gives n=14 (the other root is negative).',
    answer_text='14')
add('qa','Coordinate Geometry', 'The vertices of a triangular plot on a coordinate grid are (0,0), (6,0) and (2,5). What is its area in square units?',
    'The base on the x-axis is 6 and the perpendicular height is 5, so area=½×6×5=15 square units.',
    answer_text='15')
add('qa','Time and Work', 'A and B together complete a job in 12 days. A alone completes it in 20 days. How many days would B alone take?',
    'B’s daily rate is 1/12−1/20=(5−3)/60=1/30, so B needs 30 days.',
    answer_text='30')
add('qa','Combinatorics', 'How many positive-integer solutions are there to x+y+z=12 with x≥1, y≥2 and z≥3?',
    'Set a=x−1, b=y−2, c=z−3. Then a+b+c=6 in nonnegative integers, giving C(8,2)=28 solutions.',
    answer_text='28')
add('qa','Ratios', 'A and B invest capital in a partnership. A invests ₹40,000 for 12 months and B invests ₹60,000 for 8 months. If the total profit is ₹24,000 and profit is shared in proportion to capital multiplied by time invested, how much does B receive?',
    'Capital-time products are 40,000×12 and 60,000×8, equal at 480,000 each. Profit is split equally, so B receives ₹12,000.',
    answer_text='12000')
add('qa','Permutations', 'How many three-digit positive integers with distinct digits are divisible by 5, in total?',
    'If the units digit is 0, there are 9 choices for hundreds and 8 for tens: 72. If it is 5, there are 8 choices for hundreds (1–9 except 5) and 8 for tens: 64. Total=136.',
    answer_text='136')

# Spread MCQ keys across option positions so the answer pattern itself does not
# become a clue. Reordering keeps the keyed option text unchanged.
KEY_POSITIONS = {
    'cat-mock01-varc-01': 0, 'cat-mock01-varc-03': 0,
    'cat-mock01-varc-06': 0, 'cat-mock01-varc-07': 0,
    'cat-mock01-varc-09': 0, 'cat-mock01-varc-11': 3,
    'cat-mock01-varc-12': 3, 'cat-mock01-varc-16': 3,
    'cat-mock01-dilr-02': 0, 'cat-mock01-dilr-03': 0,
    'cat-mock01-dilr-08': 0, 'cat-mock01-dilr-12': 0,
    'cat-mock01-dilr-15': 3, 'cat-mock01-dilr-16': 3,
    'cat-mock01-qa-01': 0, 'cat-mock01-qa-02': 0,
    'cat-mock01-qa-12': 3, 'cat-mock01-qa-13': 3,
    'cat-mock01-qa-14': 3,
}
for qid, target in KEY_POSITIONS.items():
    q = BANK[qid]
    old = q['answer']
    if old == target:
        continue
    correct = q['options'].pop(old)
    q['options'].insert(target, correct)
    q['answer'] = target

assert COUNTS == {'varc': 24, 'dilr': 22, 'qa': 22}, COUNTS
assert len(BANK) == 68

PATTERN = {
    'key': 'cat',
    'label': 'CAT recent-pattern model · original practice',
    'durationMin': 120,
    'correct': 3,
    'negative': 1,
    'negativeSA': 0,
    'locked': True,
    'sections': [
        {'key': 'varc', 'short': 'VARC', 'label': 'Verbal Ability & Reading Comprehension', 'qtype': 'mixed', 'count': 24, 'durationMin': 40, 'typedNoPenalty': True},
        {'key': 'dilr', 'short': 'DILR', 'label': 'Data Interpretation & Logical Reasoning', 'qtype': 'mixed', 'count': 22, 'durationMin': 40, 'typedNoPenalty': True},
        {'key': 'qa', 'short': 'QA', 'label': 'Quantitative Aptitude', 'qtype': 'mixed', 'count': 22, 'durationMin': 40, 'typedNoPenalty': True},
    ],
    'notes': [
        'Recent-pattern practice model: 68 questions in 120 minutes, with three locked 40-minute sections.',
        '+3 for a correct answer; −1 for a wrong MCQ; no penalty for a wrong TITA answer.',
        'The paper is entirely original practice. It is not an official CAT paper, a previous-year paper, or a prediction of a future slot.'
    ],
    'routes': ['CAT practice'],
    'sourceIds': ['cat-format']
}

PAPER = {
    'id': PAPER_ID,
    'kind': 'full',
    'patternKey': 'cat',
    'exam': 'CAT-style original practice',
    'title': 'CAT Full-Length Original Mock 01',
    'subtitle': '68 original questions · CAT-style practice, not an official paper or PYQ.',
    'durationMin': 120,
    'questionCount': 68,
    'difficulty': 'Original CAT-style practice · not exam-calibrated',
    'sections': [
        {'key': 'varc', 'short': 'VARC', 'label': 'Verbal Ability & Reading Comprehension', 'qtype': 'mixed', 'count': 24, 'durationMin': 40, 'typedNoPenalty': True, 'questionIds': SECTIONS['varc']},
        {'key': 'dilr', 'short': 'DILR', 'label': 'Data Interpretation & Logical Reasoning', 'qtype': 'mixed', 'count': 22, 'durationMin': 40, 'typedNoPenalty': True, 'questionIds': SECTIONS['dilr']},
        {'key': 'qa', 'short': 'QA', 'label': 'Quantitative Aptitude', 'qtype': 'mixed', 'count': 22, 'durationMin': 40, 'typedNoPenalty': True, 'questionIds': SECTIONS['qa']},
    ],
    'notes': [
        '68 questions · 204 maximum marks · 120 minutes. Each section locks after its own 40-minute timer.',
        '+3 correct, −1 wrong MCQ, 0 wrong TITA or unattempted.',
        'Original CAT-style practice only. Not an official CAT question paper or previous-year paper; the question mix is illustrative.'
    ],
    'routes': ['CAT practice'],
    'sourceIds': ['cat-format'],
    'blueprint': {
        'varc': '16 original reading-comprehension questions across four passages, plus 8 verbal ability questions.',
        'dilr': 'Four original data/logic sets with 22 questions.',
        'qa': '22 original quantitative aptitude questions, including TITA items.'
    }
}

SOURCE = {'id': 'cat-format', 'label': 'CAT official website (confirm current notifications and test rules)', 'url': 'https://iimcat.ac.in/'}


def indented(obj, spaces=4):
    text = json.dumps(obj, ensure_ascii=False, indent=2)
    return '\n'.join((' ' * spaces) + line for line in text.splitlines())


def property_text(key, value, spaces=2):
    """Format a single JSON property without its wrapper braces."""
    lines = json.dumps({key: value}, ensure_ascii=False, indent=2).splitlines()
    return '\n'.join((' ' * spaces) + line for line in lines[1:-1])

def build_text(original):
    if not original.startswith(PREFIX) or not original.rstrip().endswith(';'):
        raise SystemExit('Unexpected mock-data.js wrapper')
    text = original
    # Ensure this generator is idempotent and never overwrites authored data.
    if PAPER_ID in text or 'cat-mock01-varc-01' in text:
        raise SystemExit('CAT Mock 01 is already in mock-data.js; refusing to duplicate it')
    patterns_end = '\n  },\n  "bank": {'
    bank_end = '\n  },\n  "papers": ['
    papers_end = '\n  ],\n  "topics": ['
    for marker in (patterns_end, bank_end, papers_end):
        if text.count(marker) != 1:
            raise SystemExit('Expected one insertion point, found %s for %r' % (text.count(marker), marker))
    # Add one pattern and one source entry with only local edits.
    psource_end = '\n  "patterns": {'
    if text.count(psource_end) != 1:
        raise SystemExit('Could not find patterns object')
    text = text.replace(patterns_end,
        ',\n' + property_text('cat', PATTERN) + patterns_end, 1)
    source_marker = '\n  ],\n  "patterns": {'
    text = text.replace(source_marker,
        ',\n' + indented(SOURCE, 4) + source_marker, 1)
    # Bank, paper and source order in the output is stable. The existing JSON is
    # otherwise untouched so unrelated generated content does not churn.
    bank_fragment = ',\n'.join(indented(v, 4) for v in BANK.values())
    # Give each bank key its name before the object value.
    bank_fragment = ',\n'.join(property_text(k, v) for k, v in BANK.items())
    text = text.replace(bank_end, ',\n' + bank_fragment + bank_end, 1)
    text = text.replace(papers_end, ',\n' + indented(PAPER, 4) + papers_end, 1)
    old_disclaimer = 'The ten-question topic drills live under Practice.'
    if text.count(old_disclaimer) != 1:
        raise SystemExit('Could not find disclaimer extension point')
    text = text.replace(old_disclaimer,
        old_disclaimer + ' The CAT Full-Length Original Mock is original timed practice, not an official CAT paper or a previous-year question set.', 1)
    return text


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true', help='verify generated CAT mock data is current')
    args = parser.parse_args()
    original = DATA_FILE.read_text(encoding='utf-8')
    # Validate the authored payload before touching the large source file.
    for sid, ids in SECTIONS.items():
        assert len(ids) == {'varc': 24, 'dilr': 22, 'qa': 22}[sid]
        for qid in ids:
            q = BANK[qid]
            assert q.get('explanation') and q.get('prompt')
            if q['qtype'] == 'mcq':
                assert len(q.get('options', [])) == 4 and len(set(q['options'])) == 4
                assert isinstance(q.get('answer'), int) and 0 <= q['answer'] < 4
            else:
                assert q.get('answerText')
    if args.check:
        try:
            data = json.loads(original[len(PREFIX):].rstrip().removesuffix(';'))
        except (ValueError, IndexError) as exc:
            raise SystemExit('mock-data.js is not valid JSON: %s' % exc)
        paper = next((p for p in data.get('papers', []) if p.get('id') == PAPER_ID), None)
        if paper != PAPER or data.get('patterns', {}).get('cat') != PATTERN:
            raise SystemExit('CAT Mock 01 paper or pattern has drifted')
        if any(data.get('bank', {}).get(qid) != q for qid, q in BANK.items()):
            raise SystemExit('CAT Mock 01 question data has drifted')
        print('CAT Mock 01 is current: 24 VARC + 22 DILR + 22 QA')
        return
    DATA_FILE.write_text(build_text(original), encoding='utf-8')
    print('Added CAT Full-Length Original Mock 01 (68 questions) to src/mock-data.js')

if __name__ == '__main__':
    main()
