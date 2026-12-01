# Six answers: Group 5, C5-A Supplier Risk Control Tower (v02)

Updated 2026-12-01 by Marwan for the showcase (K-12 §4): one sentence each, with the evidence that backs it. Every member should be able to say these. v01 (`six_answers_draft_v01.md`) was drafted from the canvas before the build; v02 uses what the frozen version V2.3 actually does.

| Question | Our one-sentence answer | Evidence (test ID / file) |
|---|---|---|
| What problem? | Brightkeel's category director can't see which of 26 suppliers are a single source, which contracts leave the company exposed and which were never assessed, because the evidence is spread over a master list, an assessment log and 24 memos. | Canvas field 2 |
| What data, from where? | The supplier master (26 suppliers), the assessment log (23 rows), the 24 memos and the rule card RR-C5, and nothing else counts. | Canvas field 3; `05_EVIDENCE/C5_sweep_log.csv` (all 24 memos read in 3 batches) |
| What type of system? | A rules tool with an AI extraction step: Claude only copies memo sentences word for word, and the page's code checks every quote and applies RR-C5 the same way every run. | Canvas fields 5 and 6; `02_WORK/extraction/` (3 batch CSVs); `05_EVIDENCE/G05_AI_crosscheck_extraction_2026-11-23.md` |
| Where is the human? | The tool only shows the risk; the category director and buyers decide what to do about it, and the tool never changes a supplier's approval. | Canvas field 9 |
| What evidence? | Every flag cites its memo sentence or file row, and every expected result was written before the run: AQ-1 to AQ-5 and all our tests match, including two independent checks. | `04_TESTS/G05_C5_test_record_v01.md` (AQ-1 to AQ-5, T-01 to T-28); `05_EVIDENCE/EVIDENCE_LIST.md` |
| What would it take here? | Real contracts and live ERP assessment data instead of memos, with access control, an audit trail, legal review of indemnity wording and an owner for supplier names. | Canvas field 11; `00_ADMIN/G05_C5-A_K-11_industrial_gap_draft_2026-11-26.md` |

## Ready for the follow-up on "What type of system?"

- **One design decision:** one offline single-file page where the AI only extracts and code applies the rules, so the result is the same every run and anyone can check the code against RR-C5 (canvas decision log, 2026-11-18).
- **One fix after a failed test:** while making T-06's inputs, Maryam found the page skipped a memo whose ID wasn't MEMO- plus digits (MEMO-T06) without any warning; since 26 Nov it names the memo and says how to fix it (`03_VERSIONS/CHANGES.md`).
- **One fix after an independent check:** Hussain's five-flag trace (T-17 to T-22) showed SUP-07's evidence quoted only the newer memo; V2.2 quotes both, MEMO-21 governing and MEMO-05 overruled (RR-C5 §5; T-26).

## The refusal we show

MEMO-20 says Quillmarsh is QUALIFIED for the "bronze range", which is not a master family for Quillmarsh (impellers), so the tool does not apply it and asks a person to check (canvas field 7; `05_EVIDENCE/G05_MEMO-20_warning_2026-11-28_Maryam.png`).
