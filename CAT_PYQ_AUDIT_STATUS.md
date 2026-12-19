# CAT PYQ audit status

**Status: incomplete.** The requested question-by-question audit of wording, options, answer keys, and explanations has not been completed. The current code/data checks establish import integrity and guard against some known parsing failures; they do not prove that every published answer is correct. Do not describe the bank as fully audited or officially verified.

## Current audit scope and counts

| Source extract | Imported records | Current key state | Audit status |
|---|---:|---|---|
| CAT 2018 Slot 1 QA extract | 12 | Source-keyed TITA subset | All 12 selected stems/answers compared with Apti4all and independently recalculated; still only 12 of 34 section questions, so not a full-slot audit |
| CAT 2018 Slot 2 QA extract | 11 | Source-keyed TITA subset | All 11 selected stems/answers compared with Apti4all and independently recalculated; still only 11 of 34 section questions, so not a full-slot audit |
| CAT 2019 Slot 1 QA extract | 11 | Source-keyed TITA subset | All 11 selected stems/answers compared with Apti4all and independently recalculated; still only 11 of 34 section questions, so not a full-slot audit |
| CAT 2019 Slot 2 QA extract | 11 | Source-keyed TITA subset | All 11 selected stems/answers compared with Apti4all and independently recalculated; still only 11 of 34 section questions, so not a full-slot audit |
| CAT 2020 | 76 | 74 scored, 2 void | All imported prompts/options and Apti4all answer values cross-checked by content in all three sections; all four DILR sets independently reconstructed with worked explanations; the missing driver-rating and exam-marks exhibits are restored in shared caselet text with provenance; six QA OCR/notation repairs documented; VARC Tang-textile item voided for conflicting/inconsistent source references; most VARC/QA explanations and passage/layout fidelity remain open; QA Q9 remains void for missing choices |
| CAT 2021 Slot 1 | 66 | 64 scored, 2 void | All 24 VARC and 22 QA stems/options text-compared; all four DILR sets independently solved with worked explanations; incomplete relationship-count cells and smoothie revenues restored with explicit provenance; VARC Q1/Q11 source-key conflicts remain unresolved and unscored; VARC/QA explanation review remains open |
| CAT 2023 Slot 1 | 66 | 64 scored, 2 void | QA/DILR answer crosswalks reviewed; selected VARC keys and OCR option text corrected; full prompt/options/explanation audit remains incomplete |
| CAT 2024 Slot 1 | 68 | 68 scored | Full key crosswalk against Apti4all completed across 24 VARC, 22 DILR and 22 QA items; two VARC placement keys corrected and two DILR items checked/derived; exact wording/options/explanation audit still incomplete |
| CAT 2025 Slots 1/2/3 | 52/55/53 | All 160 void/unscored | Incomplete OCR/source extracts, no key in supplied exports; explicitly not full mocks |

The 2025 source extracts contain fewer than the 68 expected questions per slot. They are now titled **“Source extract (partial, unscored)”**, their missing question numbers are disclosed in the paper notes, and their cards say “Open extract” rather than “Start paper.” No 2025 answer is scored. A record count is not evidence that every retained stem, option set, or passage is complete.

## CAT 2018 QA partial extracts reviewed

Fetched the full Apti4all QA pages for both 2018 slots and checked each TITA item included in Orbit against the secondary source. The selected item counts are 12/34 for Slot 1 and 11/34 for Slot 2; these are still explicitly partial extracts, not full papers. I independently recomputed every included numeric answer and confirmed the keyed value:

- Slot 1: Q1–Q5, Q20, and Q26–Q31 (12 items) match the source prompts/answers; calculations independently checked.
- Slot 2: Q1–Q5, Q20, and Q27–Q31 (11 items) match the source prompts/answers; calculations independently checked.

Source pages: [Slot 1](https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2018-qa-slot-1) · [Slot 2](https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2018-qa-slot-2). Secondary evidence only; the other 45 questions across the two 34-question QA sections are not imported or audited here.

## CAT 2019 QA partial extracts reviewed

Fetched both complete Apti4all QA section pages and compared every imported TITA item by question content. Independently recalculated the answer values for all 22 imported items:

- Slot 1: Q2, Q6, Q8, Q12, Q15, Q16, Q19, Q20, Q23, Q29, Q33 (11/34).
- Slot 2: Q6, Q10, Q11, Q14, Q17, Q22, Q26, Q29, Q31, Q32, Q34 (11/34).

Recorded answer-value crosswalks (question number = numeric answer): 2018 Slot 1 — 1=15, 2=12, 3=121000, 4=10, 5=60, 20=198, 26=54, 27=5, 28=40, 29=502, 30=32, 31=52; 2018 Slot 2 — 1=50, 2=5, 3=105, 4=48, 5=4000, 20=24, 27=36, 28=8, 29=1098, 30=24, 31=20; 2019 Slot 1 — 2=3920, 6=2, 8=9, 12=6144, 15=5, 16=13, 19=10, 20=880, 23=20, 29=9, 33=3; 2019 Slot 2 — 6=44, 10=12, 11=150, 14=48, 17=80, 22=4, 26=7, 29=4851, 31=13, 32=20920, 34=12. These values were independently recalculated; no MCQ options are claimed because the imported subsets are TITA-only.

Sources: [Slot 1](https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2019-qa-slot-1) · [Slot 2](https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2019-qa-slot-2). This verifies only the included TITA extracts; the remaining 46 QA questions and all VARC/DILR sections are outside these imports.

## CAT 2020 review in progress

Fetched all available Apti4all CAT 2020 Slot 1 VARC, DILR, and QA question/solution page chunks (secondary sources). Answer values across 26 VARC, 24 DILR, and 26 QA items were cross-checked by content. I compared the question stems and available MCQ choices across all three sections to the supplied Careers360 text extract; the extracted choices match after removing confirmed repeated page folios and applying the documented math-notation restorations. QA Q9's choices are missing from the export and remain void/unscored. Q6, Q10, Q11, Q15, Q21, and Q22 have documented OCR/notation normalization. The four DILR exhibit sets are now independently reconstructed, with both tabular data exhibits checked against the supplied extract and secondary table images. VARC passage/image-layout fidelity and systematic review of Orbit's explanations still need item-level work. Apti4all is secondary, not official IIM response-sheet verification.

Pages reviewed:

- VARC: https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2020-varc-slot-1
- DILR: https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2020-lrdi-slot-1
- QA: https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2020-qa-slot-1

### CAT 2020 DILR answer crosswalk

Fetched all four chunks of [Apti4all CAT 2020 LRDI Slot 1](https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2020-lrdi-slot-1). Matched all 24 items to Orbit by set/stem; source and Orbit use different item ordering. Source question → Orbit item → source keyed value:

`1→21 (340); 2→22 (10); 3→23 (150); 4→24 (325); 5→17 (H); 6→18 (J); 7→19 (C and E); 8→20 (E, F, H); 9→11 (Carl); 10→12 (Esha and Foni); 11→13 (Alva and Deep); 12→14 (Bithi and one of Alva/Deep); 13→15 (3); 14→16 (4); 15→01 (3.6); 16→02 (3.0); 17→03 (1700); 18→04 (1960); 19→05 (2015); 20→06 (D had a contract with Y in 2019); 21→07 (3 years); 22→08 (exactly 3 contracts); 23→09 (A and B only); 24→10 (A, B, W and X).`

The supplied export omitted the driver-rating and exam-marks table images, leaving those six-question sets without essential data in the app. Recovered the driver exhibit from the Apti4all secondary image and the student-marks exhibit from secondary CAT 2020 DILR table images; both complete tables are now rendered as accessible text in their shared passages with explicit provenance caveats. Exhaustive rating enumeration and the two possible exam-absence assignments independently support the keys; these table values are secondary-source reconstructions, not official verification.

The keyed values agree with the secondary source's worked outcomes. I independently reconstructed the medicine Venn set (source Q1–Q4 / Orbit Q21–Q24): B-only=20 from the exactly-one count; ABD-only=30 from A's total; BCD-only=10 from the exactly-three count; BC-only=20 from C's total; the treatment-group sum then forces BD-only=150. This gives B=340 and D=325, with the other queried regions 10 and 150. I also solved the musician memberships: I must be G-only, H then T-only, J M-only; the remaining membership counts imply C/E and F/G assignments consistent with all four questions, including the conditional E/F/H answer.

For the exam-marks set (source Q9–Q14 / Orbit Q11–Q16), I checked the marks table against the supplied Careers360 export and the Apti4all table image, then exhaustively tested each student's missed-subject subset against the stated average-of-best-scores rule and the global attendance constraints. Exactly two assignments satisfy all conditions: Alva misses Hindi while Deep misses Hindi+Science, or Alva misses Hindi+Science while Deep misses Hindi. In both cases Bithi misses Science+Social Science, Carl misses Mathematics only, Esha misses English only, and Foni misses English+Social Science. Thus the six source answers (Carl; Esha and Foni; Alva and Deep; Bithi plus one of Alva/Deep; 3 students missing exactly one; 4 students with definite missed-subject sets) follow independently. The student-to-score table values match the supplied extract and the secondary table image.

For the driver-rating set (source Q15–Q18 / Orbit Q1–Q4), I independently enumerated all 1–5 integer rating vectors consistent with the partially filled table, the stated counts of 5-star ratings, and the rule forbidding any rating from occurring three times. Applying the bonus rule (at least one 5 and no 1) confirms the source outcomes: Damodaran's maximum no-bonus average is 18/5=3.6; Eman's minimum bonus-eligible average is 3; among all bonus-eligible configurations, the minimum possible driver payment is Rs. 1700 and the maximum is Rs. 1960. The fixed ratings, payment bases, and bonus multipliers match the supplied Careers360 table and the secondary table image.

I independently reconstructed the 2010–2019 contract schedule for source Q19–Q24 (Orbit Q5–Q10) from the constraints: X must span 2010–2015 using the 3- and 4-year contracts; C cannot hold the 2010–2012 interval because it has no 2011 contract, fixing A/X (2010–12) and D/X (2012–15). Z's 7+3-year intervals must cover the decade; C's 3-year interval cannot be 2010–12, so B/Z is 2010–16 and C/Z is 2017–19. W's two 2012 singles go to A and C because B and D each have exactly one 2012 contract; Y then occupies B/2010 and D/2019, as D has no 2010 contract. This yields the page's answers: 2015 is a multi-contract year; only 2016–18 have one contract each; exactly three contracts occur in 2010; A and B (institutes) and W and X (vendors) have same-year overlap. All four CAT 2020 DILR sets are now independently reconstructed against their visible constraints and queried outcomes. The full 24-item table is an answer crosswalk, not official verification; independent set derivations do not replace a full item-by-item review of Orbit's explanations or all passage/layout fidelity.

Confirmed repairs:

- `cat-pyq-2020-qa-10`: removed duplicated PDF page-folio text from option A (`5544 15 15` → `5544`); independently recalculated the mean as 5544 and confirmed answer A.
- `cat-pyq-2020-qa-15`: the OCR had dropped the exponent marker, changing a power equation into a product. Restored `(x² − 7x + 11)^(x² − 13x + 42) = 1`; checked the six positive integer solutions (2, 3, 4, 5, 6, 7) and retained answer 6. The stored explanation documents the repair and cases.
- `clean_option()` now removes the publisher's duplicated page folios only when the trailing number is repeated (e.g. `3.2 20 20`), and checks guard the known option cleanup.
- `cat-pyq-2020-qa-09` remains void: the supplied source loses the choices, and the source solution page supplies only a letter key, not enough information to reconstruct the exact choice set confidently.
- `cat-pyq-2020-qa-22` (rectangular sheet; Apti4all labels the same-content question Q14, not Q22): restored the OCR-lost denominators using the source solution's geometry and an independent derivation; the perimeter is `3√π(5 + 12/π)`. Careers360's extract labels this choice A, while Apti4all's written solution labels its differently ordered choice C. Its text-rendered options are not available in the fetched page, so only the formula—not the option-letter mapping—is cross-confirmed. The flattened OCR option strings are retained as override guards.
- `cat-pyq-2020-qa-06`: restored the flattened powers to `2ˣ + 2⁻ˣ = 2 − (x − 2)²`; the left side is at least 2 (equality at x=0), while the right side is at most 2 (equality at x=2), so there are no real solutions (choice B, 0).
- `cat-pyq-2020-qa-11`: restored `x + 1/x` and the squared expression; substitution `t=x+1/x` leaves only the single real root x=1, matching the numeric response 1.
- `cat-pyq-2020-qa-21`: restored the exponent grouping as `2^(y² log₃ 5) = 5^(log₂ 3)`; logarithms give `y²=(log₂ 3)²`, and y<0 selects `log₂(1/3)` (choice A). Apti4all's same-content items are numbered Q11, Q18 and Q23 for the three expressions above; its written solutions corroborate the equations/values, although its choice ordering differs from the supplied extract.

## CAT 2021 review in progress

Fetched the complete Apti4all Slot 1 VARC, DILR, and QA question/key/solution pages across their available chunks (secondary sources) and attached the source links to the CAT 2021 paper record. Source crosswalks for QA (22), DILR (20), and VARC (24) were performed by question content rather than relying on page question numbers. All 24 VARC stems, four-choice sets, and TITA content were compared with the supplied Careers360 text extract. A normalized source-to-bank comparison matched all 22 QA stems and available option sets; keyed values were mapped to the secondary solution page, though independent calculations and explanation review remain outstanding for most QA items. For DILR, all 20 stems/options were compared; Q15/Q20's inline choices were restored as MCQs. All four sets have now been independently solved and all 20 Orbit answers have worked explanations. The source-to-Orbit item order differs: smoothie Q1–Q4→Orbit Q11–Q14; graph Q5–Q8→Orbit Q1–Q4; journal Q9–Q14→Orbit Q15–Q20; relationship network Q15–Q20→Orbit Q5–Q10. The relationship set's supplied export lost several count cells, now reconstructed in the shared passage with an explicit secondary-source caveat; the smoothie revenue values were restructured from the supplied export. Secondary sources and the source exhibit—not official IIM response records—support these repairs. VARC review identified key conflicts in the supplied secondary sources:

- `cat-pyq-2021-varc-01` (tea review, least likely support): the Careers360 key text identifies an option that appears supported by the passage, while Apti4all's solution identifies the unsupported nineteenth-century claim but its answer-choice ordering does not map reliably to the supplied extract. The semantic reading points toward that latter choice, but without a stable source-key mapping or official answer record the item is now void/unscored.
- `cat-pyq-2021-varc-11` (utopia EXCEPT): Careers360's key text selects the explicit “utopian and dystopian societies are twins” statement, while Apti4all's written solution selects a different option. The passage interpretation supports the Apti4all reading, but this source conflict is unresolved; the item is now void/unscored.
- `cat-pyq-2021-varc-07` (Classic Maya worldview): Careers360 keys the hunting-weapons-as-person-artifacts option, which depends on usefulness to humans and conflicts with the passage's explicit distinction. Apti4all's solution supports the choice about plants as persons through ecological/community relationships and nutritional needs; Orbit retains that choice (C) as its provisional interpretation, based on the passage and secondary solution.

### CAT 2021 DILR answer crosswalk and independent set checks

Source question → Orbit question → answer value: `1→11 (1 or 2); 2→12 (Ganga did not sell leftover apples); 3→13 (18, 19 or 20); 4→14 (6); 5→01 (13.5); 6→02 (8%); 7→03 (1); 8→04 (furniture < technology < office supply); 9→15 (1,2,2,3); 10→16 (8); 11→17 (only Statement A); 12→18 (logistics-count claim is false); 13→19 (July-manufacturing claim is false); 14→20 (6,5,7); 15→05 (Dhinesh, Ezhil and Fani); 16→06 ((Bharatan,Ezhil) and (Fani,Gowtham)); 17→07 (Dhinesh); 18→08 (Fani); 19→09 (3); 20→10 (4).` The source and Orbit numbering differs because the sets appear in another order in the supplied export.

- **Fruit-seller caselet (source 1–4):** Combining the cost-plus-profit product prices with hourly receipts gives two Ganga cases, two Kaveri cases, and one Narmada case. The answer outcomes follow across all five configurations: Narmada contributes one first-hour fruit salad; Kaveri contributes none; Ganga may contribute zero or one, so Q1 is 1 or 2. Ganga always leaves mango+milk (so no leftover apple); initial milk totals are 18/19/20; when three mango leftovers are specified, Kaveri must be in the mango+milk case and the total apple smoothies are 6.
- **Sales graph (source 5–8):** Re-summing the 2019 office-supply markers gives 13.5. The supplied Careers360 key line instead says 16.5; the graph values and the independent sum support Orbit's scored 13.5 value. Furniture grows from 14.5 to 15.8 (about 9%, nearest listed 8%); Phones is the only 2019-at-least-4 subcategory with growth over 25%; category maxima order as furniture, technology, office supplies. This resolves the one conflicting printed key by exhibit arithmetic; it is not an official-key check.
- **Journal allocation (source 9–14):** The 18-paper total and 2:1 group split force B=1, C=E=2, and A=D=G=H=3. The issue-capacity pattern is Jan/Apr/Jul for A and H, Jan/Apr/Oct for D, April for B, October for F, and Jan/Jul/Oct for G. Issue totals force E into April/July and C into January/October. This yields Indian total 8, country coverage in every issue, area totals 6/5/7, and disproves the specified July-Manufacturing and all-issues-two-Logistics claims.
- **Relationship network (source 15–20):** The recovered degrees are (friends/acquaintances/strangers) A 1/1/4, B 1/1/4, C 1/1/4, D 2/2/2, E 3/2/1, F 1/2/3, G 1/3/2. Exhaustive assignment of the 21 mutual pairs under the stated constraints leaves one solution, which supports all six answers. The missing count cells are labelled as a secondary-source reconstruction in Orbit; no official figure was examined.

These corrections are guarded and have regression checks. They rely on secondary sources and close reading, not official response-sheet verification. The text/choice comparison is complete for CAT 2021, but shared passage/image fidelity, independent verification of the remaining answers, and worked-explanation quality still require item-level review.

Independent CAT 2021 QA checks: `cat-pyq-2021-qa-22` has recurrence values `1, 2, 3, 2, 1, 1, 2, 3, 2, 1, …`, a period-5 sequence from index 4. Since `(2021 - 4) mod 5 = 2`, `x₂₀₂₁ = 2`; Orbit's keyed value agrees with the supplied Careers360 key. A second notation defect was found in `cat-pyq-2021-qa-04`: the Careers360 OCR drops the radical in the right-hand denominator, while Apti4all's worked solution uses `log₁₀(1/√(1−x²))`. With that reconstruction, set `A=log₁₀(1+x)`, `B=log₁₀(1−x)`; the equation gives `5−A/2+2B=−(A+B)/2`, hence `B=−2`, `x=0.99`, and `100x=99`, matching both source key and written solution. The prompt and rationale are now explicitly repaired and regression-guarded. The independent answer crosswalk by Orbit QA number is Q1–Q22: `-5<x<-2 or 3<x<9`, `19`, `127`, `99`, `13 mangoes`, `2√6`, `18`, `17`, `1000`, `931.72`, `200`, `32`, `47`, `120`, `√13`, `35`, `11:3`, `6119`, `7`, `70`, `190`, `2`. All are covered by a regression assertion. This key/value review does not certify every Orbit explanation or the rendering of the original source figures.

The supplied Careers360 CAT 2021 text export contained the complete VARC Q17 summary passage, its four choices, and the inline key, but omitted the printed question-number heading. The parser previously lost it. The question is now restored as `cat-pyq-2021-varc-17`, with answer index 3 (the fourth option), increasing CAT 2021 Slot 1 from 65 to the expected 66 questions. The key is attributed to the supplied secondary source, not represented as official IIM response-sheet verification. The export did not provide a worked solution, so the explanation says so.

## CAT 2023/2024 review in progress

Apti4all section pages were fetched for CAT 2023 VARC/DILR/QA and CAT 2024 VARC/DILR/QA, and section-source links were added to the generated paper records. Several available section pages have been reviewed in chunks, but the complete question-by-question match to Orbit—including exact wording, choices, keys, and explanations—has not been completed for either year.

CAT 2023 QA answer-text crosswalk: all 22 source questions were matched to Orbit by content (the source page and supplied paper number items in different orders). The checked source answers match Orbit's keyed answer values except for the safely unscored clock item Orbit QA Q9. Its source export has incomplete/malformed choices; Apti4all's answer label says B while the written calculation yields 24/11, and the extracted choice layout does not establish an unambiguous choice/key mapping. It remains unscored. Orbit QA Q2's four options had OCR-flattened square roots; restored them as 3√7, 4√5, 3√31, and 2√7, with the first choice independently derived from the equation and tested.

CAT 2023 DILR answer-text crosswalk: all 20 questions were matched by content to the Apti4all page, including the question-set shifts in numbering. Aside from the previously voided housing question with two accepted keys, the Orbit keyed values match the page solutions. Removed confirmed page-folio debris from DILR Q3 and Q20 choices. This crosswalk does not yet verify all source wording, diagrams, or Orbit explanations item by item.

CAT 2023 VARC cross-checks identified and corrected these items by prompt and answer text (the secondary page and supplied paper number some questions differently):

- `cat-pyq-2023-varc-05`: corrected the key to “how physical circumstances can dictate human behaviour and cultures,” matching the Inuit/Australia passage and source solution.
- `cat-pyq-2023-varc-07`: corrected the EXCEPT key to the first option, since the general dismissal of geographic explanations is the behavior being explained, not one of the listed causes.
- `cat-pyq-2023-varc-01`: restored the OCR-dropped initial P in “Postcolonial.”
- `cat-pyq-2023-varc-03`, `-10`, `-14`, and `-24`: removed trailing PDF folio digits from options; Q3 retains the unsupported north-south-connection claim as its answer.

These changes are guarded in the builder and covered by smoke checks. They do not amount to a full VARC audit; remaining question/option/explanation comparisons are outstanding.

Two CAT 2024 VARC sentence-placement keys were misaligned because the correct response is the text "Option N" (the blank), while the source answer letters reflected a different option order:

- `cat-pyq-2024-varc-05` (Renaissance music) belongs at blank 3, so the answer text is **Option 3**. Orbit had selected "Option 4"; corrected to "Option 3".
- `cat-pyq-2024-varc-22` (Silk Roads) belongs at blank 4, so the answer text is **Option 4**. Orbit had selected "Option 3"; corrected to "Option 4".

The current option arrays are guarded in the builder and both answer-text mappings have smoke tests. This is a confirmed option-order transcription defect, not an Apti4all solution conflict.

A separate source conflict was confirmed in CAT 2024 DILR Q3 (`cat-pyq-2024-dilr-03`): Apti4all's answer label says B, while its written calculation says A. Independent arithmetic on the displayed chart yields A: A loses 400/2200 ≈ 18.2%, B loses 300/2000 = 15%, F loses 200/1800 ≈ 11.1%, and G is a gain. Orbit already had key A; the explanation now records the contradiction and why A is retained. A regression check guards the key and note.

CAT 2023 DILR Q7 (`cat-pyq-2023-dilr-07`) asks which house is definitely occupied. The Apti4all worked solution states that **both B1 and D2 are correct and both were accepted by IIM Lucknow**; Orbit's single-answer scoring cannot represent both. It is now explicitly void/unscored, with the two valid choices stated in the explanation and a regression check. This raises CAT 2023 to 2 void items; the rest of that paper is not thereby verified.

CAT 2024 DILR election-margin Q22 maps to Orbit `cat-pyq-2024-dilr-09`. Apti4all's page reports no written solution. An independent four-case check of issue/attack campaign combinations and intensities 1 or 2 confirms 29 percentage points as the maximum (option A in Orbit). The explanation now gives the case-by-case formulas; a smoke assertion guards the 29% key and derivation.

## CAT 2023 VARC Slot 1 secondary-source answer crosswalk (new)

Fetched the full Apti4all CAT 2023 VARC Slot 1 question/solution page and matched its 24 questions to Orbit by unique stem and passage content (the two banks use different ordering for several questions). Source-question → Orbit-question → Apti4all answer / Orbit keyed value:

`1→03 A / north–south connection`; `2→04 B / cosmopolitanism travelled West→East`; `3→01 D / Postcolonial novels : Border-crossing`; `4→02 A / Christian-white-male travel experience`; `5→12 B / Hadza chose among alternatives`; `6→11 B / Sahlins aligns with Galbraith`; `7→10 A / cursory colonialism/racism treatment`; `8→09 D / challenge acquisitive society with alternatives`; `9→13 B / Luparii closure is not a cause`; `10→16 C / farmers and environmentalists`; `11→15 D / wolf attacks on tourists`; `12→14 A / hunting-license decline`; `13→07 A / central human role is not a reason given`; `14→06 D / no comparative prevalence claim`; `15→08 C / not a criticism: outdated interpretation`; `16→05 C / geography shapes behaviour`; `17→18 A / genetics sentence placement maps to Option 3`; `18→17 D / philosophy placement maps to Option 2`; `19→20 2`; `20→19 3`; `21→21 4123`; `22→22 4123`; `23→23 D / misinformation for power is now technology-fueled`; `24→24 C / navigation technology enabled European settlement and political dominance`. In sentence-placement items, Apti4all's letter labels correspond to its own answer-choice ordering; the Orbit values shown are the actual numbered blank positions, not those letters.

The keyed values above align with the page's answer labels and cited reasoning, including the set/paragraph items. Source access did not provide official IIM answer sheets; this is a secondary-source key/value crosswalk, not official verification. A systematic Orbit-explanation-to-source-rationale comparison and detailed explanation-quality review remain open. This crosswalk does not certify that Apti4all's own explanations are error-free.

## CAT 2023 QA Slot 1 secondary-source answer crosswalk (new)

Fetched all five chunks of Apti4all's CAT 2023 QA Slot 1 page (22 items). Matched the source order to Orbit by exact stem/content; Orbit has different ordering. For the keyed items, source answer labels and written numeric outcomes agree with Orbit's keyed answer value:

`source→Orbit: 1→20 (738); 2→19 (2); 3→11 (5:9); 4→13 (100); 5→01 (1); 6→05 (3); 7→12 (47%); 8→09 (24/11 minutes; Orbit intentionally void); 9→07 (6); 10→16 (20,808); 11→15 (972); 12→04 (10); 13→22 (19); 14→03 (15); 15→06 (2); 16→10 (26%); 17→08 (21); 18→14 (27); 19→02 (3√7); 20→21 (y, x, z in AP); 21→17 ((6, 3)); 22→18 (8:5).`

These are secondary-page answer and rationale cross-checks, not official IIM verification. I also checked the clock calculation: at 8:48, the minute hand is 24° ahead of the hour hand and the separation increases at 5.5°/minute, so a 50% increase (to 36°) takes 12/(5.5) = 24/11 minutes, agreeing with Apti4all. Orbit's clock item remains void because the local option/key reconstruction is unresolved; the source answer does not repair the missing option evidence.

A systematic item-by-item exact option-order comparison and Orbit-explanation review remain open for this section; answer-value agreement does not establish full-section fidelity.

## CAT 2024 QA Slot 1 secondary-source answer crosswalk (new)

Fetched all four chunks of [Apti4all's CAT 2024 QA Slot 1 page](https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2024-qa-slot-1) and matched the 22 items to Orbit by stem/content (the paper banks order them differently). The source-key/result crosswalk is:

`source→Orbit: 1→08 (18); 2→06 (1125√2π); 3→04 (6); 4→05 (217); 5→03 (31); 6→18 (13.26%); 7→10 (3); 8→12 (14); 9→21 (12 km/h); 10→22 (4); 11→01 (2π); 12→17 (38); 13→14 (6); 14→16 (10); 15→20 (1:80); 16→15 (66); 17→19 (−194); 18→13 (15); 19→09 (42); 20→11 (540); 21→02 (−2/3); 22→07 (31).`

Answer-value matches were checked against the source's keys and worked outcomes, with selected numerical derivations independently recalculated (including the sphere volume, annulus area, AP endpoint, and logarithm floor). Orbit QA Q6's two OCR-damaged radical choices have been restored (`1125π√2`, `750π√2`) under a source-text/options guard; its sphere-volume derivation is now explicit. Orbit QA Q8 now carries an independent derivation for the positive surd and maximum integer representation. Apti4all's explanation for source Q1 is malformed: its displayed algebra does not correctly explain the positive root, although the source key 18 is independently supported. Since `√(29−12√5)=2√5−3`, the allowed representations include `(a,b,n)=(-3,2,5)` giving 4 and `(-3,1,20)` giving 18; the maximum is 18. This illustrates why an aligned secondary key is not proof that its explanation is sound. No official IIM answer sheet was available. Full option-order/source-exhibit matching and Orbit explanation-quality review remain open.

## CAT 2024 VARC Slot 1 secondary-source answer crosswalk (new)

Fetched all nine chunks of [Apti4all's CAT 2024 VARC Slot 1 page](https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2024-varc-slot-1). Matched all 24 items to Orbit by stem and passage (different numbering/order for several items). Source question → Orbit question → source label / Orbit answer value:

`1→05 D / Option 3`; `2→23 C / cartographers now test usability due to new developments`; `3→12 A / sentence 1`; `4→04 C / bandicoots' digging alters the arid landscape`; `5→03 D / unsupported claim that it is the smallest striped marsupial`; `6→02 D / exclude invasive species`; `7→01 B / near-extinction and mainland revival effort`; `8→10 A / Option 1`; `9→09 C / economists exported methods without importing other disciplines`; `10→07 B / ironic/sarcastic shift toward openness`; `11→06 C / omitting institutional mediation`; `12→08 A / rational preference-driven decision-maker`; `13→13 B / naturalised codes hide constructed coding`; `14→18 C / neither necessarily fosters creativity`; `15→21 A / support for individual creations`; `16→20 A / regulatory advantage for large companies`; `17→19 A / creativity can be stifled by excessive organisation`; `18→17 A / films now expected to remain available`; `19→15 A / streaming platforms are unreliable cultural custodians`; `20→14 B / perpetual, platform-independent access would negate the claim`; `21→16 C / technology and host-platform churn impede digital art access`; `22→11 B / animal emotions explained by shared limbic structures`; `23→24 2`; `24→22 B / Option 4 (blank 4)`.

The secondary keyed answers and answer text in Orbit align on this crosswalk. Both sentence-placement answers are matched by blank number rather than source letter; the source page itself notes shuffled choice ordering. This is secondary evidence only. The present step matched source question/stem and answer; it did not compare every source option character-for-character or systematically validate all Orbit explanations. Official IIM response sheets were not available.

## CAT 2020 QA Slot 1 source answer crosswalk (new)

Fetched all five chunks of [Apti4all CAT 2020 QA Slot 1](https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2020-qa-slot-1). Matched the 26 Apti questions to Orbit by wording/content; these question numbers differ substantially. Source question → Orbit record → source worked value:

`1→14 (≈82 s); 2→07 (90 km/h); 3→19 (12 km/h); 4→04 (≈67% increase); 5→12 (20,000); 6→23 (≈66.4%); 7→10 (5,544); 8→25 (62); 9→08 (6); 10→15 (6 positive integers); 11→06 (0 roots); 12→01 (21); 13→26 (8 litres); 14→22 (3√π(5+12/π)); 15→13 (9); 16→17 (243); 17→09 (unresolved OCR form; Orbit remains void); 18→11 (1 root); 19→20 (46); 20→24 (84 kg); 21→03 (12 years); 22→18 (6π/25); 23→21 (log₂(1/3)); 24→02 (20); 25→05 (36); 26→16 (3).`

This crosswalk supports answer-value matching against a secondary solved page, not official verification or exact choice-letter transfer. In particular, source Q14 is the rectangle/perimeter problem and maps by content to Orbit Q22; do not confuse it with source Q22, the rhombus-circle ratio (Orbit Q18). Orbit's rectangle answer follows the displayed formula and independent geometry; no source option letter is claimed. Orbit QA Q9 (`cat-pyq-2020-qa-08`, A+B=6) and Q17 (`cat-pyq-2020-qa-09`, radical-power expression) remain void because the supplied export's choice sets/OCR are unreliable, even though Apti4all offers answer material. No key was added for them. Smoke regressions guard the CAT 2020 QA 25 keyed values, the CAT 2020 DILR 24-item crosswalk, the CAT 2020 VARC 25-item secondary answer crosswalk, and both conflict-based void records. Exact option and explanation audit of the other 24 QA items and the remaining VARC section remains incomplete.

## CAT 2020 VARC Slot 1 source crosswalk and conflict (new)

Fetched all eight chunks of [Apti4all CAT 2020 VARC Slot 1](https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2020-varc-slot-1) and matched the 26 source questions to Orbit by passage/stem. Crosswalk (source→Orbit): `1→09; 2→06; 3→08; 4→07; 5→18; 6→17; 7→16; 8→14; 9→15; 10→11; 11→10; 12→12; 13→13; 14→04; 15→01; 16→02; 17→03; 18→05; 19→21; 20→26; 21→19; 22→23; 23→22; 24→20; 25→25; 26→24.` Apti4all provides answer labels and solutions for the section, but the full option-order mapping from its page to Orbit was not systematically validated here; do not treat this content crosswalk as a complete key audit.

A new answer conflict appeared on source Q13 (Tang textile payment; Orbit `cat-pyq-2020-varc-13`). The supplied Careers360 export explicitly keys option A, “Cutting one-eighth of the fabric from a new bolt to pay the amount.” Apti4all instead labels D, but its written rationale switches between option numbers and internally says an option is economical and “not a wise decision.” The source references cannot be safely reconciled; Orbit now displays this question void/unscored and discloses why. CAT 2020 therefore has 74 scored and 2 void records (the other void is the QA radical-power item with unreliable choices). This evidence does not amount to exact option-by-option or Orbit-explanation verification for the remaining 25 VARC questions.

## Reproducibility and test results

Latest validation after voiding the unresolved CAT 2021 VARC Q1/Q11 key conflicts, restoring CAT 2021 QA Q4's missing radical, and updating Previous Year shelf-count probes for the CAT partial records: `python3 tools/build_cat_pyq.py --check`, `python3 tools/build_cat_pyq.py`, `python3 build.py`, `node tools/smoke_test.js` (**157/157 passed**), and `git diff --check` all succeeded. `node tools/topic_mocks_probe.js` and `node tools/rohtak_pattern_probe.js` also passed after their count assertions were updated. The builder reports seven 2020–2025 papers and 436 questions. These checks validate generation and the added regressions; they do not establish complete coverage or universal answer correctness.

## Work still required for “every single”

1. Complete the remaining item-level coverage across the 2018/2019 extracts and the 2020–2025 bank. All imported 2018/2019 TITA records have been cross-checked against secondary-source prompts/answers and independently recalculated; these are partial QA subsets, not complete sections, and Orbit's explanation quality still needs review. CAT 2020 stems/available choices and source answer values were compared, but passage/set-exhibit fidelity, independent keys, and worked explanations remain open. CAT 2021 stems/options and secondary QA answer values were cross-checked, but all-item independent QA solving remains open; disputed VARC Q1/Q11 are void, and shared passage fidelity, independent VARC/DILR validation, and explanation quality remain open. CAT 2023/2024 answer crosswalks exist, but exact prompt/option matching, exhibit fidelity, and Orbit explanation review remain incomplete.
2. Independently derive/check every answer and explanation where possible; secondary answer-key transcription alone is not independent verification. Distinguish provisional keys from final/official keys wherever verifiable.
3. Resolve all missing-number gaps in the 2025 exports by comparing full source question papers; retain missing items as unavailable unless complete wording/options and a reliable key are sourced.
4. Inspect every OCR-damaged stem, chart/table, option set, and set passage; void or remove records that cannot be reliably reconstructed.
5. Re-run the parser/build, `node tools/smoke_test.js`, and relevant structural checks after changes. Update this status file with item-level evidence and unresolved exceptions.

## Source provenance limitation

The generated bank links to Careers360's CAT paper resource page and labels it a **secondary source**, not official IIM response sheets. Apti4all pages were used for answer/solution cross-checks, including the selected CAT 2018 Slot 1 TITA items; these secondary-source checks do not substitute for official response sheets and do not turn partial extracts into full-paper audits. Official candidate response sheets/answer keys may require sign-in and should not be claimed verified unless the actual relevant paper/key is examined.
