# Independent scientific referee report, round 2

*Archived copy. Two event-level details are marked [redacted for release]; nothing else is changed.*

## Executive assessment

**Revise before release.** The amended frozen analysis reproduces. I find 21 versus 545 recorded freight/tank casualty activities, seasonal NB2 RR 0.476, conservative interval 0.02095–12.531, **INCONCLUSIVE**, and **method not validated**. The high end of that interval alone precludes an equivalence claim even for recorded activities per index. Neither ascertainment nor passage exposure is identified. The revision substantially improves the main text and makes the exploratory results much easier to assess.

Two release blockers remain. The new prior-art comparison explicitly claims agreement with a finding of no Triangle-specific excess. That contradicts the central result. The aggregate-only release assurance also fails for the supplied repository, and even the current prose uniquely identifies a raw activity. Both defects are repairable without changing the frozen test. The other corrections below do not block release.

## Round-one disposition

| R1 requirement | Status | Independent finding |
|---|---|---|
| 1 · FATAL · framing and gate | PARTLY | README and REPORT lead with uncertainty and the failed gate, distinguish the index from risk and withdraw the twofold bound, typicality and trade-lane claims. Figure 1 uses the index. The new Hotham comparison in PRIOR_ART reverses that restraint. Figure 2 still needs the denominator in its caption. |
| 2 · FATAL · port losses, comparator dependence, flags, engine and Hatteras | RESOLVED | The substantive qualifications are present. I recover the masked and unmasked loss counts, harbour concentration, band disagreement and influence shifts. No evidence for engine predominance is asserted. X2 is exploratory and leaves C1 unchanged. A new flag join error and incomplete E2 definition need correction below. |
| 3 · NON-FATAL · novelty, timing and exposure evidence | PARTLY | Both predecessors are cited and priority is bounded. The local chronology and A1 rationale are visible. The dated erratum improves the layer description. Several timing, year and coverage statements remain stronger than the evidence. |
| 4 · NON-FATAL · refits, numerical reporting, graphics, sensitivity and archives | PARTLY | Passenger, E2 M2, C2 exact, X2 padding, domain disclosure, small limits, seventh band, plots and versioned outputs are materially improved. Diagnostics, A3 row selection, year alignment and endpoint wording remain incomplete. |
| 5 · NON-FATAL · replication, attribution and minimisation | PARTLY | Directories, executable helpers, manifest, checksum failure handling, history file and referee documents are present. HEAD drops the two CSVs. Distribution of the supplied history would still release them. The explicit aggregate-only assurance makes that a separate release blocker here. |

## Independent reconstruction

I reviewed the specified documents, amendments, response, scripts, all results tables including v1, both PNGs visually, tracked file inventory, timed Git stats and exported log at HEAD 621a650. I used the supplied interpreter and requested nice invocation. The sandbox denied changing priority but ran the scripts. No package analysis module or historical event table supplied my counts. Audit code and logs are in `_referee_audit/` (`check.py`, `raster.py`, `wb.py`, `check.log`, `primary.log`, `wb.log`). Only the disjoint primary regions belong in the raster label grid. An initial diagnostic including overlapping controls was discarded.

All 22 SHA-256 digests match. I selected whole qualifying MISLE rows by date with stable file-order ties and valid western coordinates, assigned projected points to the supplied polygons, and reconstructed E2 across activity rows. I used the supplied geometry and covariates, independently summed regional Mollweide pixel centres after expm1 for all 11 years, and checked the 12-year mean with 2003 repeated. Maximum absolute annual discrepancy across 880 sums was 0.000171 or less. All 80 primary counts and offsets' underlying exposures agree. I independently summed passenger pixels. I used the 236 supplied A2 pieces for refits, checked their endpoint sums by band, reconciled ship counts and exposures to every unit and checked band flags by distances to Natural Earth US land. I did not regenerate every polygon, independently rasterise every A2 or X2 piece, authenticate the archive capture, or run a fresh network build.

I fitted NB2 by ML with rescaled offsets, Poisson starting coefficients, initial dispersion 2 and observed-information Wald limits using 1.96. Some strict-tolerance refits issued precision warnings, with scores close to zero and matching likelihoods. The following comparisons use current JSON values rounded independently. Intervals are 95%.

| Check | Independent | Authors |
|---|---|---|
| Triangle / boxes, seasonal Triangle counts | 21 / 545, DJF through SON 3/10/4/4 | 21 / 545, same monthly sums |
| Mean annual index | 32,134,974.69 / 220,281,901.37 | 32,134,974.69 / 220,281,901.37 |
| M1, alpha | 0.475835 [0.086452, 2.619004], 2.77451 | 0.475835 [0.086452, 2.619004], 2.77451 |
| M1u, alpha | 0.512366 [0.020949, 12.531071], 2.57651 | 0.512366 [0.020949, 12.531072], 2.57651 |
| Envelope and rule | [0.020949, 12.531071], INCONCLUSIVE | [0.020949, 12.531072], INCONCLUSIVE |
| M2 | 2.88609 [1.05895, 7.86580] | 2.88609 [1.05895, 7.86580] |
| A3 omit 2013 outcomes, 21 / 501 | M1 0.52207 [0.08832, 3.08599], M1u 0.56182 [0.02309, 13.67172] | 0.52207 [0.08832, 3.08599], 0.56182 [0.02309, 13.67173] |
| A3 position screen as coded, 19 / 537 | M1 0.44372 [0.07775, 2.53222], M1u 0.47883 [0.01869, 12.26428] | 0.44372 [0.07775, 2.53222], 0.47883 [0.01869, 12.26428] |
| Passenger M1, 14 / 1,552 | 0.08361 [0.00534, 1.30953], alpha 7.45133, log L −364.0613 | Same |
| E2 M2, 1 / 360 | 1.43741 [0.14605, 14.14727], alpha 0.59261, log L −199.7011 | Same |
| C2 conditional, 8 / 3 in 2,196 / 1,083 days | 1.31512 [0.31565, 7.69660], upper-tail p 0.48130 | Same |

M1u supplies both envelope limits in the primary and both A3 checks. Each interval contains 1 and extends past 2. This is the prespecified decision rule, with no guarantee of conservative coverage for dependence, one treated region or systematic error.

| Ship bands | Independent MH | Authors MH | Independent NB with band effects | Authors NB |
|---|---|---|---|---|
| All | 0.55608 [0.35155, 0.87962] | 0.55608 [0.35155, 0.87962] | 0.87669 [0.36766, 2.09044] | 0.87669 [0.36766, 2.09044] |
| Omit B037 | 0.79278 [0.49981, 1.25748] | Same | 0.91021 [0.40532, 2.04401] | Same |
| ≥150 km | 1.32480 [0.79060, 2.21995] | Same | 1.33459 [0.52842, 3.37069] | Same |

At the MH estimate I obtain conditional binomial deviance 26.03845 on 6 df, nominal p 0.0002190, identical to A3. Minimising deviance gives 26.02759. The small difference explains R1's 26.03. The corresponding MH-based subset deviances are 17.2441 and 6.8828. Sparse strata and repeated units limit calibration. The 500–750 km one-sided p of 0.02044 does not survive seven Bonferroni comparisons. Neither restriction estimates a preferred risk ratio.

## Numerical and narrative reconciliation

- All eleven §4.1 count pairs, M1 estimates, intervals and envelope decisions agree at printed precision. Additional M1 checks in table order give all craft 0.15321, E2 0.02723, 2009–13 0.49406, ports kept 1.65314, sign flip 0.61672, 2011 0.42045 and on-disk values 0.28771. The pooled Poisson result 0.26413 [0.17082, 0.40843], rank 50/79, 36 zeros, minimum zero-box centre distance 242.527 km and relative-offset factors 47.734 and 3.152 agree. Positive rates range from 0.01587 to 2.01588 per million cumulative units. The two models weight heterogeneous boxes differently.
- The Triangle has 16 distinct nonmissing locating vessel IDs and 18 US flags. Types are 15 material failures without class or subclass, three floodings and one each fire, cargo damage and collision. Keeping discs gives 90 ships, one ship activity coded actual total loss [mechanism redacted for release], four E2 and three actual total loss locating rows across craft. Removing discs leaves one E2, one activity [details redacted for release]. The archived size, readme date and 2012–15 withholding numbers check out.
- The B037 waterway counts 74/45/43/40, total 291 and nearest-band 281 agree. All seven §6 rate ratios, printed limits, band counts and bracketed flags agree with locating rows. All-vessel MH 0.19374 and NB 0.68489 and E2 MH 0.04849 agree with the results. The dominant box and the reversal away from shore justify the caution in both summaries.
- C1 ships H/N/S 13/154/6 and all craft 829/448/140, C3 758/566 and 3,276/4,717 agree. Their reported ratios and limits match. The N waterway counts 50/20/17 check out. The padded X2 exposures 2.15538/1.92678/2.34891 million give 0.44083 and 0.93149 with the reported counts, consistent with R1's independent windows. C2 gives p 0.07810 for 10 of 11 and conditional power 0.08852 at RR 2. C1 fails for ships despite the all-craft elevation, C2 fails and C3 passes. The gate remains closed.
- The delivered map uses disc-cut geometry and cumulative exposure. The band plot shows seven bands, an open labelled zero and a downward marker for the clipped lower limit. Its last count label overlaps the interval. The three v1 files match the originals in 2ff4862 byte for byte. Current JSON parses strictly. Historical main and controls each retain three NaNs.
- The timed unsigned commits on 12 December 2026 (UTC−5) are 6244afc 13:05:58, 4536373 13:12:43, 22fc08e 13:14:03, e4038fe 13:23:57, 544dc6e 13:25:04, 2ff4862 13:39:56, 14626aa 14:13:58 and 621a650 14:16:16. The exported log ends at the penultimate commit. The ordering supports freeze, A1, controls, main with A2 specification, A2 output, A3 and prose revision. It cannot establish inspection or execution order. A1 explicitly acknowledges prior event assignments.

## Required fixes

### FATAL 1 · Remove the contradictory scientific conclusion

`PRIOR_ART.md`, Hotham bullet, says “no Triangle-specific excess” agrees with this study. That is an affirmative negative conclusion in the revised release. Replace it with a statement that the endpoints and denominators differ and this study cannot decide whether an excess exists. [Hotham's metadata and abstract](https://api.datacite.org/dois/10.5281/zenodo.23856868) support the date and 8 versus 2.8 and 7.7 comparisons. [NOAA](https://oceanservice.noaa.gov/facts/bermudatri.html) and [Rebellion Research](https://www.rebellionresearch.com/the-mystery-of-the-bermuda-triangle-a-scientific-analysis) support the narrower background. Nothing in that literature turns the failed gate into evidence of ordinary risk.

### FATAL 2 · Make the aggregate-only assurance true for the distributed artifact

HEAD has no event CSV, but 2ff4862 contains 47,809 and 48,119 data rows with activity IDs, timestamps and coordinates. Deletion in 14626aa leaves both reachable in a normal clone. Distribute a vetted snapshot or clean publication history with the chronology retained separately. No need to destroy the private working history. Even a HEAD snapshot needs redaction. REPORT §4.1 and R1 §(i) give coordinates and event details for one activity [event type redacted for release]. Matching just its type and the less precise published coordinates selects **one** raw activity. Remove those coordinates from both public copies, mark redactions in the archived review and minimise other singleton combinations such as year, service and loss mechanism. Retain aggregate port-loss counts. Verify the final artifact and reachable objects, excluding raw and audit directories. I found no obvious machine paths, secrets, personal casualty names or vessel-name lists in current tracked files. This is a linkage and disclosure problem, without evidence of a credential leak.

### NON-FATAL 1 · Use locating rows consistently and correct E2

- `src/a3_checks.py` lines 38–40 and 91–94 take the first raw row per activity, irrespective of eligibility, time or vessel. Three comparison flags change. REPORT §1 and A3 give **217**, while the §6 brackets sum to the correct **214/545**. The Triangle total remains 18/21. Select a whole locating row once in build.py, avoiding column-wise first-nonmissing substitution, and carry its fields locally through all checks. Publish aggregate band flags.
- The same error changes seven screening decisions. The stated algorithm on locating rows flags **41** activities instead of 46, including two Triangle and six comparison ships. I get **19/539**, M1 0.44090 [0.07800, 2.49221], M1u 0.47244 [0.01943, 11.48807], INCONCLUSIVE. Record the correction with versions. Call these potential discrepancies. A description of ocean north of a bay can match the BAY regex legitimately.
- REPORT §1 omits both constructive total loss statuses from E2. **27 of 360** comparison activities qualify only through those statuses. Its abbreviated definition would yield 333. State the full any-vessel status and any-qualifying-event rule, and define the locating row as earliest qualifying valid position with file-order ties. README should say distinct IDs.

### NON-FATAL 2 · Clarify exposure, truncation, geometry and ascertainment

- A3 drops 2013 outcomes while retaining its spatial exposure. Only the common multiplier cancels. Excluding that annual layer changes mean indices to 30,338,151.62 and 215,318,456.41. My matched refit gives M1 0.54157 [0.09245, 3.17256], M1u 0.58329 [0.02433, 13.98447], still INCONCLUSIVE. Label the original outcome-only check and show the aligned result. Withholding persists in 2012.
- Replace README's “same years” and PRIOR_ART's unqualified year match with the 2003 substitution. The 2011 sensitivity uses the adjusted 2011 layer. The [preparation code](https://github.com/OHI-Science/impact_acceleration/blob/master/stressors/shipping/prepare_shipping_data.Rmd) supports smoothing, the five-year reference and log inversion, but its trailing example and forward loop differ. Attribute once-per-cell counting to the described Walbridge method and qualify transfer to the exact production layer. Replace “covers all traffic” with a mixed-fleet index of incomplete coverage. Correct the frozen transit cross-reference to §5. The 48× and 3.2× scenarios scale relative offsets, not literal bounded shares or passage risks.
- README and REPORT §1 assert decreasing recording completeness as fact. Recorded rates and case flags do not identify detection probabilities. Say completeness may vary. The halving example requires other factors fixed and comparable true exposure even within a band. Specify ≥500 km for the offshore flag description (11/12 and 20/23). C3 includes port water outside the study units. Qualify Hatteras consistently as the ship contrast.
- The 859.09 km distance refers to the outline centroid, versus 857.60 km for masked water. Twenty events are nearer than the model centroid. Document how 549 km was approximated. Literal published midpoints give 561.21 km, while truncating the last band near 1,192 km gives about 549. The 4,868 km geodesic perimeter differs from the 4,869 km rounded projected value. Label the convention and keep the disclosed 79-box domain decision.

### NON-FATAL 3 · Complete diagnostics and distinguish frozen from supplementary evidence

REPORT §5 pairs the ship conditional result with the all-craft NB Wald result. Explicitly report the frozen ship Wald failure (alpha about 3.8×10⁻⁸, undefined SE and p), with the exact check supplemental. All-craft exact gives 1.26032 [0.56180, 3.09464], p 0.3510, versus Wald p 0.2781. State the day offset and absence of monthly exposure. Remove blanket warning suppression in run_all.sh and analyze.py, require convergence or a documented score check, log boundary and null reasons, and label archival JSON as nonstandard. The A2 single-start fit differs slightly from A3 (0.876667 versus 0.876687). Identify the version. Label band intervals unadjusted and specify per-index rates in Figure 2. Limit “every frozen sensitivity” to the M1/M1u verdict rows. M2 and Poisson intervals exclude unity in opposite directions. Keep A3 clearly post-outcome outside the frozen heading.

### NON-FATAL 4 · Qualify provenance and repair remaining reproducibility claims

- Prefer “locally frozen, amended before outcome inspection according to the authors” to unqualified registration and computation claims. Cite the substantial endpoint change in README too. Preserve original freeze texts with dated corrections for stale A2 geography and coverage language. README's “every number” overstates results coverage, including waterway counts, flags by band and the domain calculation. The response also overstates what appears in README. Remove editorial `README.md.cuts` from publication.
- I recover all six crop histograms, exact global class addition, eastward increments 74.43% and 70.37%, and the 23,364,653 global positives. The ≥99.9998% claim holds across uncut units for **>10,000** in global and commercial (minimums 99.999855% and 99.999853%). At the literal 10^4.5 threshold global falls to 99.999444%. Specify the threshold and mask in §2.1. Distinguish the passenger exception. Keep the cause open. Add the commercial and adjacency checks to QA. Mark obsolete hours/km columns in exposure.csv as rejected proxies.
- Shell syntax passes. The manifest and fresh-directory fixes address R1's immediate faults. One existing crop still skips all six downloads, leaving partial reruns stuck at verification. Check all expected files individually. Include Natural Earth DBF, SHX and projection sidecars or hash archives. Document uv, curl, shasum, ZIP64 extraction and temporary space. Add array/grid checks independent of compressed TIFF bytes and test a clean build. Narrow “checks every input” until then.
- Licence categories are consistent with [Natural Earth](https://www.naturalearthdata.com/about/), the [World Bank catalogue](https://datacatalog.worldbank.org/search/dataset/0037580/global-shipping-traffic-density), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and [KNB metadata](https://knb.ecoinformatics.org/knb/d1/mn/v2/object/doi:10.5063/F1NZ85ZN). Credit dataset creator **Melanie Frazier** alongside the Halpern et al. paper. Link the World Bank dataset directly and state that cropped sums are distributed while source rasters are excluded. The project licence is appropriately scoped. [17 USC §105](https://www.law.cornell.edu/uscode/text/17/105) concerns US government authorship and provides no privacy clearance.

Only the two FATAL items block release. No replacement primary model or rescoring of the gate is warranted.

VERDICT: REVISE
