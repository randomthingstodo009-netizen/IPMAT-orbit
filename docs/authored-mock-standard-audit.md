# Authored mock-paper standard audit

**Audit date:** 18 December 2026  
**Scope:** every full-length authored mock in `src/mock-data.js`; previous-year papers are excluded. This is an exam-by-exam review, not a pooled IPMAT benchmark.

## Inventory and benchmark

| Claimed pattern | Authored papers audited | Benchmark used |
| --- | ---: | --- |
| IIM Indore / IPMAT Indore | 10 (`indore-exam-05`–`14`) | IIM Indore's 2026 admission procedure confirms QA-MCQ, QA-SA and VA, 40 minutes per section, +4 for correct and −1 for wrong MCQ answers, with no SA penalty. Question mix and rigor are additionally compared with the repository's Indore PYQs (most recent 2025–26 analysis); sectionals and papers from other exams are not used as the Indore difficulty baseline. |
| IIM Rohtak / IPMAT Rohtak | 3 (`rohtak-04`–`06`) | IIM Rohtak's 2026 admission page confirms 40 QA, 40 LR and 40 VA MCQs in a 120-minute test, +4/−1. Content mix and measured difficulty are checked against Rohtak PYQs/analysis separately. Post-2020 Rohtak paper reconstructions online are treated as secondary analysis, not as official released papers. |
| JIPMAT | 2 (`jipmat-01`–`02`) | NTA's JIPMAT notice confirms CBT, MCQ format and 150 minutes. Section/question distribution and content checks are cross-checked against JIPMAT-specific PYQ records; the NTA notice itself does not publish the item split. |
| IIM Bangalore UG Admissions Test | 3 (`iimb-ug-01`–`03`) | IIMB's UG admissions procedure confirms a 60-MCQ test over 135 minutes, split QADI 30 / LR 15 / VARC 15 for the current cycle. This is separate from IIMB's DBE entrance test. |
| IIM Kozhikode BMS Aptitude Test | 1 (`kozhikode-01`) | IIM Kozhikode's own BMS test-format page: two timed 60-minute sections, VA 50 and QA 50, 100 MCQs, 120 minutes, +3/−1. |
| IIM Bangalore BBA DBE Entrance Test | 1 (`dbe-01`) | IIMB's official DBE admissions/sample-paper material: 60 questions in 90 minutes across QA-DI, VARC, LR and General Awareness. Kept distinct from the IIMB UG Admissions Test. |
| CAT-style original | 1 (`cat-original-01`) | CAT 2025 reported paper format and the local CAT original-paper blueprint: VARC 24, DILR 22, QA 22, 120 minutes with 40-minute section locks. It is clearly labelled original practice, not a CAT PYQ. |
| **Total** | **21** | Each family retained its own reference. |

## Checks run and outcomes

- `tools/exam_standard.py`, `tools/indore_meta_gate.py`, `tools/indore_stem_gate.py`, `tools/indore_subtitle_gate.py`, `tools/indore_level_gate.py`, `tools/indore_rigor_gate.py`, and `tools/mock_clone_gate.py`: all 10 Indore mocks pass their pattern, content, difficulty, answerability, description, and inter-paper-distinctness checks. The rigor report compares the mocks with Indore 2025–26 PYQs only.
- `tools/rohtak_standard.py`, `tools/rohtak_content.py`, `tools/rohtak_pyq_notes.py`, `tools/rohtak_rebuild.py --check`, and `tools/raise_standard.py --check`: all three Rohtak mocks pass after the one correction below. These gates separately verify section mix, difficulty band, content consistency, answer-key spread and reproducibility.
- `tools/paper_standard.py`: all 21 mocks pass the four-pattern shape/content audit (JIPMAT, IIMB UG, Kozhikode BMS and DBE are assessed against their own section layouts). It reports 55 *warnings* for short shared stems in the wider paper set; these are not errors, and are not evidence by themselves of a mock defect.
- `tools/standard_gate.py --items`: 1,868 mock questions compared with 1,441 real-paper questions; zero below the gate's format/overlap floor. This is an automated proxy, not a substitute for the named-exam pattern/content checks.
- `tools/mock_content_faults.py`, `tools/verify_puzzles.py`, `tools/mock_answerable.py`, and `tools/paper_duplicate_gate.py`: authored-question integrity passed (keys, answer explanations/options, determinate puzzles, printed setup and no cross-paper duplicate prompts).
- `tools/build_cat_mock01.py --check` and `tools/cat_mock01_probe.js`: the CAT paper reproduces from its builder and passes its 68-question blueprint, type/key balance, catalogue separation and timing/scoring probe.
- Bank-wide `tools/audit_bank.py`: zero structural errors, zero key mismatches and zero unsolved algebra explanations. This is a broad integrity check and is not used to benchmark one exam against another.

## Correction made

`nsx-dig-m1-q19` appears in `rohtak-05` QA. Its explanation already correctly identifies 42 as the result, and its answer key points to option 42. The Rohtak content gate nevertheless found the item lacked the dedicated `shortcut` and `trap` fields required by the mock's coaching notes. Added those fields by extracting the already-present, question-specific shortcut and trap from its explanation; no prompt, option, key or scoring changed. The Rohtak standard and content gates now pass.

## Source notes and limits

Primary pattern references:

- [IIM Indore IPM 2026–31 admission procedure](https://iimidr.ac.in/wp-content/uploads/2026/01/AdmissionProcedure_IPM-2026-31_-Domestic-Applicants.pdf)
- [IIM Rohtak IPM admissions](https://www.iimrohtak.ac.in/ipm-admission.php)
- [NTA JIPMAT 2025 public notice](https://nta.ac.in/Download/Notice/Notice_20250211174104.pdf)
- [IIMB UG admissions procedure 2026](https://ug.iimb.ac.in/wp-content/uploads/2026/10/UG-Admissions-Process_2026.pdf)
- [IIM Kozhikode BMS Aptitude Test format](https://iimk.ac.in/academic-programmes/BMS/bms-aptitude-test-format)
- [IIMB BBA DBE admissions](https://dbe.iimb.ac.in/admissions/) and its [official sample questions](https://dbe.iimb.ac.in/wp-content/uploads/2024/06/IIMB-DBE-Sample-Questions5.pdf)
- [CAT 2025 question-count analysis](https://news.careers360.com/cat-2025-exam-pattern-unchanged-all-you-need-know-about-section-wise-questions-selection-process-marking-scheme-iim-kozhikode) reports the 68-question 24/22/22 split. CAT IIM notices are authoritative for session length/section locks; the item-count split is not claimed to come from the CAT bulletin.

The online Rohtak 2025/26 topic distributions and difficulty reports are coaching/candidate analyses, not an officially released complete paper. They were used as directional supporting evidence only; official IIM Rohtak material governs the pattern. NTA's JIPMAT notice likewise confirms duration and MCQ mode but not the distribution among sections. For both, the audit avoids presenting secondary topic counts as official facts.

The connected Drive search surfaced an Indore 2019 text transcription and a scanned/typed IMS mock-test source; Dropbox returned no matching papers. The Drive material was treated as supporting reference rather than primary authority. The local PYQ bank and public official institute/NTA materials supplied the exam-specific benchmarks above.
