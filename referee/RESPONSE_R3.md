# Response to referee round 3 (VERDICT: REVISE; one FATAL item)

Round 3 was the last round allowed by this program's rules (at most three; only FATAL items block). Its one FATAL item, an incomplete
redaction, was fixed after the round and was not re-refereed. We checked the fix ourselves by searching every released file.

## FATAL: complete the redaction
- `RESPONSE_R1.md`: the year and mechanism attached to the port-kept total loss are replaced by "[details redacted for release]".
- The service description of the single masked E2 activity is removed from README, REPORT and the archived R1 and R2 reports.
- References to the position-discrepant record's event type are generalised in RESPONSE_R2 and the archived R2 report.
- The release is again a fresh single-commit snapshot of vetted files; raw and audit directories are excluded.

## Non-fatal items done
CITATION keyword "inconclusive result"; Hatteras labelled as the freight/tank-ship contrast (all-vessel C1 was elevated) in README and REPORT
§8; README states the two failed controls as expectations that were not detected; the 2011 sensitivity labelled as the adjusted layer; the
locating-row definition in REPORT §3 now matches §1; "locally frozen" in README.

## Non-fatal items not done (stated here for readers)
- `build.py` still selects the locating row column by column. Service and both coordinates agree with whole-row selection on all 45,529 rows
  (referee's check). Vessel IDs and waterway names can differ, which is why A3 uses whole rows. The A3 equivalence check compares latitude only.
- Blanket warning suppression remains; the historical v1 JSON files contain NaN (nonstandard JSON). Current JSON is strict.
- The A2 single-start NB (0.876667) and the A3 multi-start NB (0.876687) differ in the sixth digit.
- Figure 2 caption does not name the index; the fetch script's partial-rerun weakness and missing Natural Earth sidecar hashes remain;
  `wb_qa.py` covers global per-unit shares only (the referee's commercial, class-addition and adjacency checks are in the R1-R3 reports).
- The historical A2 text (1,500 km span, reporting-decline wording) is kept as written; REPORT gives the corrected values.
