# Response to referee round 1 (VERDICT: REVISE)

*Archived copy; one event-level detail marked [redacted for release] after referee round 3.*

The frozen result, verdict and gate are unchanged. All changes are in framing, reporting, fits and reproduction. Version 1 outputs are kept as
`results/*_v1.json`. New checks are amendment A3 (`FREEZE_AMENDMENTS.txt`, `src/a3_checks.py`, `results/a3_checks.json`).

## 1. FATAL: framing
- Title, README, REPORT §1 and figure titles now say "recorded casualties per unit of shipping-intensity index". REPORT §1 and §2 state what
  the index is (once-per-cell tracks, smoothed, 2011-dominated) and that the ratio is not a risk ratio.
- INCONCLUSIVE and "method not validated" come first in REPORT and README. The 0.48 point estimate is no longer highlighted.
- Removed: the "rules out more than ~2x" claim, "typical / ordinary water" claims, and the asserted US-flag trade-lane explanation. REPORT §6
  now says no bound on true risk follows, with the referee's ascertainment example.
- The per-vessel-km and per-transit forms are described as the same index times a constant (REPORT §2).

## 2. FATAL: missing qualifications
- Port-kept counts (90 ship activities incl. one coded Actual Total Loss [details redacted for release]; 4 E2 and 3 ATL rows across craft) and the masked-only definition of
  "one loss" are in REPORT §1 and README. E2 is described as composite.
- Harbour dominance: B037's 291 of 545 events, by waterway (REPORT §4.2).
- Band heterogeneity (deviance 26.0 on 6 df), the seventh band (0 vs 1), drop-B037 and >=150 km influence checks, and US-flag counts per band
  are reported beside the pooled A2 numbers (REPORT §6, README). A2 is labelled exploratory; controls are not rescored.
- "Engine failures" replaced by the event-type counts (15 Material Failure with no further detail). Hatteras is "not detected as elevated;
  cannot separate hazard from reporting, route mix or denominator error".
- M2: the centroid critique is kept as a possible, not established, explanation.

## 3. Novelty, timing, A1
- PRIOR_ART.md rewritten: Hotham 2026, Rebellion Research and NOAA cited; the claim narrowed to this endpoint and design within a bounded search.
- Timing paragraph (REPORT §3): commit order supports the sequence but cannot certify what was viewed; A1 described as written before spatial
  outcomes, after assignment code and overall counts existed, with the endpoint change explicit.
- A1 erratum added (pixel counts, neighbourhood maximum, coastal share, class ranges, cause not established, QA before disc removal,
  smoothing, 2003 counted twice, once-per-cell tracks).

## 4. Fits, sensitivities, outputs
- NB fitting is multi-start (several optimisers and dispersion starts; highest finite log-likelihood; llf recorded). Passenger is now
  0.08 [0.005, 1.31] (alpha 7.45), E2 M2 1.44 [0.15, 14.1]; all other estimates unchanged.
- C2: conditional exact test added (1.32 [0.32, 7.70], p = 0.48). NaN written as null.
- X2 windows padded: 0.441 [0.149, 1.09] and 0.931 [0.661, 1.30].
- Domain discrepancy documented (A3, REPORT §3); frozen 79 boxes kept.
- New sensitivities: 2013 dropped (0.52, conservative 0.02-13.7) and discordant positions removed (0.44, 0.02-12.3), both INCONCLUSIVE.
- Wording: zero boxes have centres >= 242.5 km out; the Triangle spans about 12-1,192 km; small limits printed with enough digits.
- Figure 1 uses the disc-masked geometry and the model's cumulative offset (12-year counts / (mean annual index x 12)); Figure 2 marks zero
  and clipped limits.
- Not changed: column-wise first-row selection in `load_events`; the referee found no service changes from it.

## 5. Reproduction and data
- `fetch.sh` / `fetch_halpern.sh`: create directories, `curl -f`, tracked manifest at `src/halpern_manifest.txt`, exit non-zero on any bad hash.
  `run_all.sh` includes A3.
- `GIT_HISTORY_WORKING_REPO.txt` and `referee/` are now present.
- Event-level CSVs are no longer tracked or released; `src/build.py` rebuilds them locally. Aggregates only.
- Licences and attribution listed in REPORT §9 and README; the project licence is scoped to original content.
