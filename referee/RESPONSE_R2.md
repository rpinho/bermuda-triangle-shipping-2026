# Response to referee round 2 (VERDICT: REVISE)

The frozen result, verdict and gate are unchanged.

## FATAL 1: contradictory conclusion in PRIOR_ART
The Hotham bullet now says the endpoints and denominators differ and that this inconclusive test cannot decide whether an excess exists, so it
neither agrees nor disagrees with his. "Year-matched" is replaced by the 2003-for-2002 substitution and "a smoothed intensity index".

## FATAL 2: aggregate-only release
- The release is a fresh single-commit snapshot of the vetted files. The working history (which contained the event-level CSVs in 2ff4862)
  is not published; its commit log with times is kept as `GIT_HISTORY_WORKING_REPO.txt`.
- Redacted: the details of one position-discrepant record in REPORT §4.1, and the details of the two single total-loss records
  in REPORT §1 and README. The archived R1 and R2 reports mark the same details "[redacted for release]".
- Port-loss counts are kept as aggregates.

## Non-fatal items
1. Locating rows: `a3_checks.py` now selects the whole locating row (A3 v2). 41 flagged (not 46), position check 19/539 (M1 0.44, conservative
   0.02-11.5), box US-flag 214. E2 is defined in full (Actual or Constructive Total Loss on any row, or a qualifying sinking, capsize or
   abandonment event). The locating-row definition is stated. README says distinct vessel IDs. `build.py` is unchanged; the check shows it
   gives identical activities, service and positions.
2. Exposure, truncation, geometry, ascertainment: aligned-exposure truncation added (0.54, 0.02-14.0). The 2003 substitution is stated in README and
   PRIOR_ART. Once-per-cell counting is attributed to Walbridge's described method, not confirmed for the production layer. "Mixed-fleet index of
   incomplete coverage" is used. The transit cross-reference is FREEZE §5. Break-even factors are relative offset multipliers. Completeness "may
   vary". The halving example states its conditions. The flag description covers ≥500 km (11/12 and 20/23). C3's port water outside the units
   is noted. Hatteras is labelled as the ship contrast. "Outline centroid" is used, and the 549 km approximation is explained (561 km with literal
   midpoints).
3. Diagnostics: the frozen C2 ship Wald failure is reported (alpha ~4e-8, undefined test), with the exact test labelled supplementary. The day
   offset and the absence of monthly exposure are stated. "Every frozen sensitivity" is limited to the M1/M1u rule, and M2 and Poisson are named.
   A3 rows are labelled post-outcome. Band CIs are labelled unadjusted. Not done: removing warning suppression and the A2 single-start vs A3
   multi-start difference (0.876667 vs 0.876687); these are noted here.
4. Provenance and reproduction: the provenance wording is "frozen locally and, according to the authors, amended before outcome inspection",
   and the endpoint change is mentioned in README. The ">10,000, units before disc removal" threshold and the passenger exception are stated.
   README no longer says "every number". `README.md.cuts` is not in the release. The fetch caveats (partial reruns, tools, temporary space) are
   documented. Melanie Frazier is credited. The World Bank dataset is linked, with distributed regional sums stated and the hours/km columns
   marked as rejected proxies.
