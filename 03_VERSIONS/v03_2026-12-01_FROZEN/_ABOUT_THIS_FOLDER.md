# v03, 2026-12-01, _FROZEN (CP-9a feature freeze)

The tool as frozen after the tutor's reply of 2026-12-01 ("The build is done, so stop adding features"). Version label on the page: **V2.3, 2026-12-01**. From here on only fixes, each recorded in `03_VERSIONS/CHANGES.md` under "Fixes after the freeze".

- `control_tower.html`: the local copy with the pack inputs and our 3 batch CSVs built in. Use this for the demo (double-click to open, works offline).
- `netlify_public/index.html`: the public copy, the same page with no built-in data (opens empty, files loaded by hand). This is the file on https://riskcontroltowerv2.netlify.app/.
- `make_public_copy.py`: how the public copy is made from the local one (run from the repo root; it reads and writes the `02_WORK/` paths).
- `dev_tests/`: the logic tests (ALL PASSED on this copy) and the rule choices README.
- `extraction/`: the three memo batch files built into the local copy.
- `04_TESTS/`: the test record (.md and .xlsx) and every invented test input. At the freeze: AQ-1 to AQ-5 and T-01 to T-28, all MATCH.

Not copied: the pack itself (`01_PACK_AS_ISSUED/`, never edited) and the evidence (`05_EVIDENCE/`).
