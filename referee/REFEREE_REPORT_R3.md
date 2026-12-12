# Independent referee report, round 3

## Executive assessment

**Revise before publication. One release blocker remains.** The scientific conclusion is appropriately inconclusive. I reproduce 21 versus 545 recorded freight/tank casualty activities, seasonal NB2 rate ratio 0.476 and decision interval 0.02095–12.531. Two ship controls fail the pass criteria. The method is **not validated**. Neither passage exposure nor recording completeness is identified. Even on the recorded-activity scale the interval admits large excesses. The revised prior-art comparison respects that uncertainty.

The fresh history removes the event tables. An archived **author response** still discloses the year and mechanism of a unique loss. I matched it to exactly one activity in the supplied MISLE extract. The release assurance therefore fails the specified disclosure test. No reanalysis or gate change is needed to fix it.

## Round-2 disposition

| Item | Status | Finding |
|---|---|---|
| FATAL 1 · Hotham comparison | RESOLVED | PRIOR_ART separates the endpoints and denominators and explicitly declines to infer agreement or disagreement. No contrary study conclusion found elsewhere in the current narrative. |
| FATAL 2 · Aggregate-only distribution | PARTLY | Clean Git history and corrected main text and referee reports. A singleton survives in RESPONSE_R1. |
| NON-FATAL 1 · Locating row and E2 | PARTLY | A3 v2 results and full E2 definition check out. The build still selects column by column. The automated equivalence check is incomplete. |
| NON-FATAL 2 · Exposure, truncation, geometry and ascertainment | PARTLY | Aligned check, substitution, relative offsets, withholding, distance approximation, offshore flags and principal caveats are present. Some layer, Hatteras and historical wording remains inaccurate or ambiguous. |
| NON-FATAL 3 · Diagnostics and frozen evidence | PARTLY | Ship Wald failure, supplementary exact result, calendar offset, exploratory labels and unadjusted intervals are clear. Warning suppression, fit acceptance, archive and figure issues remain. |
| NON-FATAL 4 · Provenance and reproduction | PARTLY | Timing caveat, endpoint switch, threshold, passenger exception, attribution and fetch limitations are improved. Registration language, QA and rerun safeguards still need work. |

## FATAL · Complete the redaction in the distributed snapshot

In `referee/RESPONSE_R1.md:15`, the parenthesis after the port-kept ship count gives both year and mechanism with loss status. I extracted those two fields from the text, selected the port-kept Triangle freight/tank activities by whole locating row and matched the stated status, year and event type. **One distinct activity** matches, also when mechanism is checked across its rows. I omit the values here. This is the precise combination R2 asked to minimise. The marked edits in the two referee reports do not cover this file.

Retain the aggregate counts, replace the identifying clause with a marked redaction and check all archived responses as well as reports. For consistency remove the unnecessary service description attached to the sole masked E2 in README, REPORT and both archived reviews. Generalise the references to the position-discrepant event in RESPONSE_R2 and R2's redaction instructions too. Only one screened Triangle ship activity has the named event type. Ordinary count-one cells in prespecified aggregates are distinct from attaching extra case details. The tables provide no guarantee of anonymity against someone rebuilding the public source.

**Publish a replacement clean snapshot.** A deletion in a child commit would leave the current response reachable. Recheck the final object set and export only vetted files, excluding raw and audit directories. The working log may remain separate.

## Independent checks

I examined snapshot `a4a862b`. All refs and the full local object inventory agree on one commit, five trees and 44 blobs for 44 tracked files. Full Git integrity checking without reflogs reported no dangling objects. The old hashes in the text log do not constitute Git ancestry. No tracked event table, event identifier list, case coordinates or timestamp series found. The GeoPackages each contain one polygon feature layer with unit or region attributes. I inspected both figures, PNG chunks, aggregate schemas, archived outputs, prose and source. I found no evident credentials, machine-specific absolute paths, casualty names or vessel lists. Author and citation identifiers appear intentional. The coordinates I found in the reviews concern geography or raster QA. The prior case coordinates and the other loss's year/mechanism were absent.

All 22 SHA-256 checks passed. I used the supplied Python environment and independent code in `_referee_audit/check.py` and `results.py`. The sandbox denied the requested priority change under `nice -n 15` but allowed execution. I read MISLE directly, excluded environmental damage from casualty-role candidates, stably sorted valid western positions by time with file order for ties, selected whole rows, restricted years, joined supplied polygons and measured distances against Natural Earth. I used published annual regional sums, counting 2003 twice, and rebuilt the seasonal and unit counts. I did not regenerate polygons or raster sums, fetch external inputs, authenticate the private chronology or perform a clean network build.

| Independent NB2 fits | Triangle / boxes | M1 RR [95% Wald CI] | M1u RR [95% Wald CI] |
|---|---|---|---|
| Primary | 21 / 545 | 0.47583 [0.08645, 2.61900] | 0.51237 [0.02095, 12.53107] |
| Position screen v2 | 19 / 539 | 0.44090 [0.07800, 2.49221] | 0.47244 [0.01943, 11.48808] |
| Through 2012, aligned | 21 / 501 | 0.54157 [0.09245, 3.17256] | 0.58329 [0.02433, 13.98447] |

I used Poisson starts and rescaled offsets. Two initial BFGS fits warned at tight tolerance. Newton refinement gave maximum absolute score below 1e−12 for all six fits. M1u sets both decision limits in each case. All three are INCONCLUSIVE. The envelope does not address dependence or systematic bias.

- The screen flags 41 activities including two Triangle and six box ships. Case-insensitive US flags give 18/21 and 214/545. All seven bands and bracketed counts agree, including 11/12 and 20/23 at ≥500 km. I find 16 distinct nonmissing Triangle vessel IDs, the stated event-type distribution and 20 events nearer than the outline centroid.
- Keeping discs gives 90 ship activities, one ship locating row coded actual total loss, four E2 and three actual total loss locating rows across craft. Removing discs gives 1 versus 360 E2, including 27 comparison activities qualifying solely through constructive loss.
- Aligned mean indices are 30,338,151.62 and 215,318,456.41. The outcome-only M1 in JSON is 0.52207. The code retains a common 12-year multiplier even for shortened periods. It cancels from these ratios.
- All 12 REPORT §4.1 rows agree with current JSON at printed precision. M2 2.886 and Poisson 0.264 exclude unity in opposite directions. The §6 band estimates, pooled results and influence checks agree. The gate follows C1 ship RR 0.147, C2 undefined Wald test and C3 RR 55.015. C2 supplementary exact RR 1.315, p 0.481 does not rescue the gate. All-craft C2 Wald p 0.278 and exact p 0.351 are different tests.

## NON-FATAL · Remaining corrections

1. **Row selection and verification.** Use one whole-row selector in build and A3. In `src/a3_checks.py`, `position_differs` compares latitude alone and `missing` checks membership in one direction against an unrestricted set. Compare both coordinates, dates and both ID sets after equal year filtering. My comparison on 45,529 rows confirms service and both coordinates here. Column-wise first can change other fields, including 141 vessel IDs and 164 waterway values. A3 correctly uses whole rows for these. Specify the environmental exclusion in REPORT §1 and avoid the shorter “first casualty event” definition in §3.
2. **Interpretation.** Label §4.1's 2011 layer as adjusted. Carry §2's uncertainty about production counting into the opening summary. Qualify Hatteras as the ship contrast in README and §8 since all-craft C1 is elevated. Clarify that the two README control descriptions are hypotheses that failed. Add a dated A2 correction to the historical 1,500 km span and categorical reporting decline. Keep the original text intact. Replace the CFF keyword “negative result” with “inconclusive result”. Use “locally frozen” consistently in titles and PRIOR_ART. Attribute pre-inspection timing to the authors throughout, particularly REPORT §§2–3. A1 acknowledges completed assignments. An unsigned exported log cannot establish inspection order.
3. **Diagnostics and presentation.** Remove blanket warning suppression, record convergence or score checks and reasons for undefined results, and label the three NaNs each in historical main and controls as nonstandard JSON. Current JSON passes. Identify A2 single-start 0.876667 versus A3 multi-start 0.876687 where used. Both round to 0.88. Name the shipping-index denominator in Figure 2 and move the last count label off the interval. Separate the clearly marked A3 rows from the frozen heading.
4. **Reproduction and credits.** Shell syntax passes. One existing crop still skips the entire download loop. Check each expected file, verify archives before extraction, cover Natural Earth sidecars, add compression-independent grid and array checks, and test a clean build. Extend `wb_qa.py` beyond global per-unit shares to commercial shares, class addition and adjacency. Documenting partial reruns does not repair them. LICENSE appropriately separates original and third-party material. REPORT §9 supplies the World Bank link and distinguishes derived sums from source rasters. Mirror that distinction in README. No independent legal clearance is implied.

Only the disclosure finding blocks release.

VERDICT: REVISE
