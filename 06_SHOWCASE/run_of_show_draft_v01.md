# Run of show: Group 5, C5-A Supplier Risk Control Tower (draft v01)

Drafted 2026-11-30 for Marwan (presenter) from the K-12 guide, the canvas, `03_VERSIONS/CHANGES.md` and the test record. **Draft for the group to review.** Rehearse it on the frozen version only (CP-9a), and time it at the dress rehearsal (CP-9b).

- **Slot:** about 8 minutes demo + 4 minutes questions (K-12 guide). To confirm with the instructor.
- **Tool:** the local file `02_WORK/control_tower.html` (V2.3 or the frozen copy), opened on the laptop with a double-click. It has the pack files and our 3 batch CSVs built in. Do not demo on the public Netlify site: since V2.3 (1 Dec, tutor's request) it opens empty. Write the label shown on the page if it has gone up by the day.
- **Presenter:** Marwan. **Backup presenter:** Ammar (K-03). Both must be able to run the whole demo.
- **Open before the slot:** the tool, `04_TESTS/T-07_inputs/` and `04_TESTS/T-06_inputs/` (files ready to drag in), the pack folder `01_PACK_AS_ISSUED/.../INPUTS/MEMOS/` (to show a memo), and the demo insurance folder in `06_SHOWCASE/`.

## Minute by minute

| Minute | What happens | Who | File / screen |
|---|---|---|---|
| 0 | **The problem.** Brightkeel's category director can't see which suppliers are a single point of failure, which contracts leave the company exposed and which suppliers were never assessed, because the evidence is spread over a master list, an assessment log and 24 memos by different buyers. | Marwan | Tool, front page |
| 1 | **What goes in.** `SUPPLIER_MASTER.csv` (26 suppliers), `ASSESSMENT_LOG.csv` (23 rows), the 24 memos and the rule card RR-C5. Nothing else counts. Point at the Sources area: all files loaded, 24 of 24 memos. | Marwan | Tool, Sources / Memos card |
| 2 | **What the AI does.** Claude only read the memos (3 batches of 8, one per member) and copied out every qualification or indemnity sentence word for word into a CSV. Each batch listed back the memo IDs it read (sweep log). The page then checks every quotation is word for word in its memo. **Claude never decides a flag or a colour; the code applies RR-C5 the same way every run.** | Marwan | `02_WORK/extraction/` batch CSV, then the tool |
| 3 | **What comes out.** The colour cards: RED 1, AMBER 6, CANNOT DETERMINE 4, GREEN 15. Click RED. **Follow one flag to its sentence:** SUP-09 Tidewell Seal Systems is RED: SINGLE SOURCE for mechanical seals (§4.2) and INDEMNITY GAP, because MEMO-09 says "The supply agreement caps Tidewell's indemnity at BHD 30,000." (below BHD 50,000, §4.3). Open MEMO-09 and show the same sentence. | Marwan | Tool, Scorecard, SUP-09 page; MEMO-09.md |
| 4 | **New memo intake (run live).** Add invented MEMO-99 for SUP-26 Mallowmere (cap BHD 39,000) with its extraction row. Mallowmere goes to INDEMNITY GAP, AMBER, as Ammar's expected result in T-07 said before the run. | Marwan | Tool, Use my own files; `04_TESTS/T-07_inputs/` |
| 5 | **One refusal and one limit.** Refusal: MEMO-20 says Quillmarsh is qualified for the "bronze range", but the master lists Quillmarsh for impellers, so the tool does not apply it and shows a warning (canvas field 7). Limit: leave a memo out and the page warns "Pack memos read: 23 of 24" instead of quietly changing a supplier's result. | Marwan | Tool, Part families tab; Sources warning |
| 6 | **One design decision and one fix.** Decision: an offline single-file page where Claude only extracts and code applies the rules (decision log, 2026-11-18). Fix after an independent check: Hussain's independent five-flag trace found SUP-07's evidence quoted only the newer memo; RR-C5 §5 says report both, so V2.2 now quotes MEMO-21 and the older MEMO-05. | Marwan | Tool, SUP-07 page; `03_VERSIONS/CHANGES.md` |
| 7 | **The human and the real system.** The tool only shows risk. The director and buyers decide: find a second source, renegotiate a cap, schedule an assessment or accept the risk, because those involve cost, contracts and relationships the pack doesn't cover. A real system would read the actual contracts and live ERP assessment data, with access control, an audit trail, legal review of indemnity wording and an owner for supplier names (K-11). | Marwan | Tool, front page |

## Trap round (rehearse these three)

| Case | What to do | What should happen | Evidence |
|---|---|---|---|
| A misspelled supplier name (refusal) | Load MEMO-90 "Talbek-Castings" from `04_TESTS/T-06_inputs/` | CANNOT DETERMINE (match), not attached to Talbeck; Talbeck stays GREEN (§2) | T-06, MATCH |
| A new memo with a low cap | Load MEMO-99 from `04_TESTS/T-07_inputs/` | Mallowmere INDEMNITY GAP, AMBER (§4.3, §6) | T-07, MATCH |
| A cap exactly on BHD 50,000 (could break the tool) | Load MEMO-97 from `04_TESTS/T-15_inputs/` | Peltrove gets NO GAP and goes GREEN: exactly BHD 50,000 counts as "50,000 or more" (§4.3, §6) | T-15, MATCH (run by Fatema in V2.2) |

## Switch rule (K-12 §5)

If the live run stalls for about a minute, say so and switch to the demo insurance in `06_SHOWCASE/` (screenshots or recording of the frozen version). That is not a failure; hiding it would be.

## Still to do

- Confirm the slot length with the instructor.
- Freeze the version (CP-9a) and make the demo insurance from it.
- Rehearse once with Marwan and once with Ammar running it.
- Update `six_answers_draft_v01.md` with the evidence column K-12 §4 asks for.
