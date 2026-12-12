# Independent referee report

*Archived copy. Three event-level details (coordinates, year and mechanism of single records) are marked [redacted for release] at referee round 2's request; nothing else is changed.*

## Executive assessment

**Major revision.** The amended frozen analysis is reproducible. My reconstruction from the raw records and rasters gives 21 versus 545 qualifying activities, seasonal NB2 RR 0.476 (0.086–2.619), unit NB2 RR 0.512 (0.021–12.53), and the same conservative interval of 0.021–12.53. The answer is **INCONCLUSIVE**. C1 and C2 fail and C3 passes. The method is **not validated** under the authors’ own rule. Commit order supports the declared sequence but cannot certify blindness. Rejecting the World Bank counts as literal exposure and undoing the Halpern log transform are well supported.

**The study measures recorded activities per shipping-intensity index. It cannot establish ordinary risk per passing ship or exclude a twofold increase.** The source method can count a vessel just once per cell despite repeated passages. Flag-specific traffic and ascertainment are unknown. Distance matching leaves major differences between harbours and open water. One New York box contributes 291 of 545 comparison events. Omitting it moves the exploratory Mantel–Haenszel estimate from 0.56 (0.35–0.88) to 0.79 (0.50–1.26). Restricting to bands at least 150 km out gives NB2 1.33 (0.53–3.37). These are influence checks, not preferred replacements. The published exploratory NB upper limit itself is 2.09. The Hatteras null, engine-failure description, unqualified loss counts and broad novelty claim also need correction. A credible descriptive study remains possible. Release as written would mislead.

## Scope and evidence

I read the named documents, scripts, result tables and history, inspected both figures, and verified **22/22 SHA-256 hashes** including the archive, extracted table and all eleven annual rasters. This establishes agreement with the supplied manifest. I did not redownload the full World Bank archives or independently authenticate the archive capture. Local checks and downloaded source notes are in `_referee_audit/`. Use `r.py`, then `recheck.py` (loads my `a.py` with both US flag spellings and a cached buffer), then `band.py` and `geo.py`. Complementary checks are in `wb.py`, `more.py` and `sens.py`. I used the supplied interpreter with the requested nice command. The sandbox reported that it could not change process priority. The scripts ran successfully with regional windows and strips. The main reconstruction imports no package analysis code. Sensitivity refits also use the supplied intermediate tables as a separate check.

## (a) Timing and protocol

All six commits show matching author and committer times on 12 December 2026, UTC−05. None is signed.

| Time | Commit | Evidence |
|---|---|---|
| 13:05:58 | 6244afc | Freeze, geometry, units and crop code. No spatial outcomes. The freeze discloses prior schema, completeness and marginal counts. |
| 13:12:43 | 4536373 | A1 switches denominator and locating-vessel service, adds WB QA and analysis code. No committed casualty results. |
| 13:14:03 | 22fc08e | Adds log inversion and two sensitivities. |
| 13:23:57 | e4038fe | First committed control results, including Triangle seasonal counts. |
| 13:25:04 | 544dc6e | Main results and explicitly post-outcome A2 specification and code together. |
| 13:39:56 | 2ff4862 | A2 results, derived data, figures and narrative. |

This supports a prospective local freeze relative to **committed spatial results**. A1 admits assignments were already written. The initial build prints overall lengths. Neither a local history nor the one-minute separation between control and main commits proves what was viewed or run when. No evidence of backdating emerged. Describe A1 as reportedly pre-inspection, with the substantial endpoint change explicit. Narrowing to freight/tank improves comparability but leaves fleet mismatch. A2 clearly discloses what was known. The frozen answer comes first in both documents, yet the highlighted RR and confident takeaways undermine the no-headline gate. Keep the failed gate and uncertainty first throughout.

## (b) World Bank/IMF

The [catalogue](https://datacatalog.worldbank.org/search/dataset/0037580/global-shipping-traffic-density) describes hourly position counts including stationary traffic. I reproduced the histogram bins and these percentages of positive mass above 10,000.

| Crop | Positive pixels | Maximum | Percent |
|---|---:|---:|---:|
| Global | 23,364,653 | 50,510,818 | 99.999944 |
| Commercial | 22,131,131 | 48,381,187 | 99.999948 |
| Fishing | 1,054,517 | 484,824 | 99.94417 |
| Passenger | 1,352,326 | 27,862 | 7.33832 |
| Leisure | 595,633 | 2,685,761 | 100 |
| Oil/gas | 101,292 | 787,426 | 100 |

Global has 1,045 pixels in log10 bins 2.5–4.5. Minimum global high-value share across the uncut units is 99.999855%, Triangle 99.999951%. The 20×20 neighbourhood at 28° N, 70° W contains 49 high pixels with maximum 17,909,033, implying about 330 continuously present ships under a one-per-hour interpretation. The exact coordinate indexes 2,476,406. Stationary ships, repeats within hours and anchorage concentration warrant caution about inferring occupancy. They fail to explain the spatial arithmetic.

**An alternative is indexing or encoding.** Among horizontally adjacent high leisure pixels, 74.43% increase by exactly one eastward and none decrease by one (108,465 pairs). Oil/gas gives 70.37% and zero (17,694 pairs). IDs assigned in scan order or aggregated feature IDs are plausible. Global equals the five class grids added pixel by pixel, with zero residual everywhere. This is consistent with upstream encoding or a field-selection error propagated into the total. A valid identifier could be innocuous in its source table. There is no demonstrated decoding to hours here. Avoid declaring the precise cause or universal corruption. Passenger lacks this signature and a binary footprint may still be useful. Reject literal global hours and speed-weighted km. The claimed original ZIP and auxiliary histogram checks lack archived evidence here.

## (c) What Halpern measures

The [KNB record](https://doi.org/10.5063/F1NZ85ZN) calls these files raw. The [preparation notebook](https://github.com/OHI-Science/impact_acceleration/blob/master/stressors/shipping/prepare_shipping_data.Rmd) multiplies a master grid by coarse factors, logs with natural log of one plus intensity, then rescales using a mean of annual quantiles, 8.051329. Its intermediate filenames alone do not prove the export mapping. My strip scan gives 2005 global maximum 8.88952668. Stronger evidence comes from 34,318,164 jointly positive regional pixels in 2005 and 2011. Their year ratios have **29,428 distinct values** rounded to six decimals on disk, **763 after expm1**. Recovery of coarse multiplicative factors strongly supports A1.

The notebook describes three-year smoothing against a 2009–13 mean, gap filling and nearest-neighbour resampling. Its example uses trailing years while the loop selects year through year+2. Verify the production vintage before specifying alignment. A literal annual ratio to 2011 and an unadjusted 2011 base are inaccurate descriptions. A static fine pattern dominated by 2011, older voluntary data and smoothed 1°×2° altimeter changes cannot recover historical route shifts, monthly traffic or local changes. The code counts 2003 twice in a 12-year mean. Spell this out.

[Walbridge §2.5.3](https://dusk.geo.orst.edu/djl/theses/walbridge-master-thesis.pdf#page=38) explicitly counts a vessel only once in a traversed cell. Confirm whether that convention persisted in the precise master used here. Repeat services may be severely downweighted. Even traversal counts on equal-area pixels require comparable path lengths per hit, headings, sampling and ship mix. Straight-line interpolation can cross land. Satellite message collisions in dense traffic can depress coastal exposure and hence the Triangle RR. Sparse offshore reception can reverse that effect. Voluntary routes and national fleets are selective, long reporting gaps straighten paths, and coarse altimeter detections reflect ship size and occupancy as well as movement. Gap filling can affect narrow waterways disproportionately. Neither all traffic nor its coverage matches MISLE freight/tank exactly. Use an index unless validated against independent distances and repeat voyages.

## (d) Independent primary reconstruction

I read the tab-separated raw table by field position, selected the casualty role, excluded environmental damage events, rejected missing/zero coordinates and nonnegative longitude, stably sorted timestamps, retained the first qualifying row per activity, then applied years 2002–13 and Freight Ship/Tank Ship service. File order resolves ties. I reconstructed the WGS84 geodesic boundary, LAEA squares, land and US polygons, and parsed the 26 port coordinates from the freeze. I tested projected event points and Mollweide pixel centres against the resulting polygons. I averaged back-transformed annual grids before spatial summation. All 80 counts match the CSV individually and maximum absolute exposure difference is below 0.000000004. No zero offsets. Triangle DJF/MAM/JJA/SON counts are 3/10/4/4.

| Quantity | Independent | Package |
|---|---:|---:|
| Activities T / boxes | 21 / 545 | 21 / 545 |
| Mean index T / boxes | 32,134,974.69 / 220,281,901.37 | 32,134,974.69 / 220,281,901.37 |
| M1 RR and 95% limits | 0.475835 (0.086455–2.618922) | 0.475835 (0.086452–2.619004) |
| M1 alpha | 2.77451 | 2.77451 |
| M1u | 0.512366 (0.020951–12.53033) | 0.512366 (0.020949–12.53107) |
| M1u alpha | 2.57651 | 2.57651 |
| M2 | 2.88609 (1.05897–7.86565) | 2.88609 (1.05895–7.86580) |
| Pooled Poisson RR | 0.264134 | 0.264134 |
| Box rates strictly lower | 50/79 (63.29%) | 63.29% |
| Wider interval and verdict | 0.021–12.53, INCONCLUSIVE | Same |

NB2 ML used an intercept, Triangle indicator, season indicators and exposure times 12 times season-day fraction, then one row per unit without season. Tiny limit differences reflect the normal quantile versus 1.96. The code takes an envelope, identical here to M1u. This is a decision convention without guaranteed coverage for spatial dependence or systematic error. Four seasons share a unit, only one region is treated, and the NB reference differs from a pooled traffic-weighted rate. A rank among small boxes with 36 zeros is descriptive. It cannot establish typicality.

## (e) Positive controls

| Test | Independent result | Package and decision |
|---|---|---|
| C1 ships | H 13, N 154, S 6. RR 0.147 (0.077–0.259), upper-tail p ≈ 1 | Same, fail |
| C1 all | 829 vs 588, 2.551 (2.292–2.840) | Same, secondary pass |
| C2 ships | 8 vs 3, 1.315, alpha near zero | 1.315, undefined Wald test, fail |
| C2 all | 23 vs 9, 1.260 (0.583–2.724), p ≈ 0.278 | Same, fail |
| C3 ships | 758 vs 566, 55.015 (49.274–61.452) | Same, pass |
| C3 all | 3,276 vs 4,717, 28.530 (27.278–29.837) | Same, pass |

For C1 and C3 I conditioned on total events with null binomial probability proportional to exposure. H/N/S indices are 2.531/2.212/2.368 million, C3 ports/rest 6.145/252.417 million. C3 includes approach waters outside the study polygons. Its contrast mixes reporting, manoeuvring, stationary casualties and exposure error. It cannot validate an offshore risk multiplier.

The C1 diagnosis has substance. N includes 50 Elizabeth River, 20 James River and 17 Chesapeake Bay ship activities. The disc misses much of Hampton Roads. H includes 279 Hatteras Channel and 109 Pamlico Sound activities across all craft. The X2 cut polygons intersect 659 of 829 H activities. X2 is a fair disclosed sensitivity, but also removes the first 5 km, selecting away some shoal risk. It cannot rescue the gate. I reproduce 6 vs 23+4 ships and 54 vs 65+50 all. With padded windows H/N/S indices are 2.15538/1.92678/2.34891 million. Rounding offsets down and lengths to nearest in `explore_strata.py` clips edge cells and reproduces their 2.13977/1.91575/2.33719. Corrected RRs are 0.441 (0.149–1.090) and 0.931 (0.661–1.298), versus 0.442 and 0.933. H alone versus S is about 1.63. N supplies 23 of 27 comparator ships, 20 US-flag. The pooled contrast supports failure to detect the specified elevation. It cannot distinguish hazard from reporting, route mix or denominator bias, or establish historical change.

C2 has 108 included months. The NB dispersion is on the Poisson boundary. I obtained a finite log-RR SE of 0.677 with slightly different numerical scaling. Conditional Poisson gives p = 0.481 and exact two-sided RR limits about 0.32–7.70. At 11 total, null summer probability 183/273.25, even 10 successes give p = 0.078. All 11 are needed at 5%, giving only 8.9% conditional power at true RR 2. Underpowered, not literally powerless. Traffic seasonality remains uncontrolled.

## (f) Reporting and distance

The MISLE readme covers closed US investigations. [USCG reporting guidance](https://media.defense.gov/2017/Jul/14/2001777730/-1/-1/0/NAVIC-01-15_MARINE_CASUALTY_REPORTING20150721.PDF) illustrates flag, jurisdiction and event-specific exceptions. A uniform 1,000 km catchment has no such basis. The readme also lists **1,406 withheld vessel events in 2013**, 421 in 2012. Quantify truncation sensitivity.

M2 uses an 859.1 km centroid and also a 14.62% ocean-area fraction within 200 nm. Assigning a single log distance loses the gradient. Twenty of 21 events are nearer than the centroid, yet 12 are at least 500 km out. Approximate exposure-weighted distance using band midpoints is 549 km. The centroid critique is credible. A2 changes aggregation, covariates, weighting and dependence assumptions simultaneously, so it does not prove the reason for M2 or uniquely correct it.

I independently split the 80 regions into 236 pieces and recovered all seven ship contrasts.

| km | T events (US) | Box events (US) | RR |
|---|---:|---:|---:|
| 0–50 | 2 (1) | 365 (97) | 0.130 |
| 50–150 | 1 (0) | 83 (49) | 0.145 |
| 150–300 | 3 (3) | 46 (32) | 0.674 |
| 300–500 | 3 (3) | 28 (16) | 0.806 |
| 500–750 | 9 (8) | 17 (16) | 2.650 |
| 750–1000 | 3 (3) | 5 (4) | 2.478 |
| 1000–1600 | 0 (0) | 1 (0) | 0 |

MH 0.5561 (0.3515–0.8796) and NB 0.8767 (0.3677–2.0903), alpha 0.7773, agree. The common-RR conditional binomial deviance is 26.03 on 6 df (nominal p ≈ 0.00022, sparse and dependent cells warrant caution). The 500–750 result alone fails a seven-test correction. Band effects and NB dispersion do not account for shared units, repeated vessels, or spatially correlated errors.

B037 contributes 281 of 365 nearest-band comparisons. Its 291 total include Newark Bay 74, Upper Bay 45, Arthur Kill 43 and Kill Van Kull 40. Removing B037 gives MH 0.793 (0.500–1.257), NB 0.910 (0.405–2.044). At ≥150 km MH is 1.325 (0.791–2.220), NB 1.335 (0.529–3.372). These post hoc checks demonstrate dependence on comparator choice.

Both US name variants yield 18/21 versus 214/545. These are selected cases. More US traffic in T could increase relative detection and inflate the observed ratio. More unrecorded foreign traffic or less complete offshore capture in T could depress it. A US trade-lane explanation requires flag-specific exposure. Even a constant T/box detection ratio of 0.5 would double a risk ratio inferred from the observed one, all else equal. No defensible upper bound on true risk follows.

## (g) Geometry and transit interpretation

WGS84 geodesic area is 1,145,170.4 km² and perimeter 4,868.15 km. Densified LAEA gives 1,145,170.2 and 4,868.69, consistent with the freeze at its precision. Ocean area is 1,139,668 km² and after discs 1,136,261 km². The 26 centres form 25 connected disc components. The post-cut Triangle spans approximately **12–1,192 km** from US land by polygon buffering. The outline touches the US. Neither extends to 1,500 km.

The projected grid reproduces 79 disjoint comparison squares outside T, 90,000 km² before masking, minimum ocean fraction 0.50087. LAEA preserves area, with some distance distortion. The 1,000 km test applies to square centres, including centres on land, and allows more distant water. The US set includes Puerto Rico and USVI. Natural Earth removes land symmetrically but leaves bays, rivers and shoreline classification uncertainty. The domain in `geometry.py` projects only four corners, joining them with straight lines. Testing literal geographic centroid limits adds a square at 24.0343° N, 97.3198° W with zero events and index 186,562. With 80 boxes M1 is 0.477 and M1u 0.515 (0.021–12.64). Preserve the original and document this small deviation.

For isotropic stationary random lines hitting a planar convex body, πA/P gives 738.94 km and 235.62 km. The projected outline is an approximation. Routing is directional, entry and exit are constrained and the masked regions are perforated. Multiplying two per-distance rates by the same 739 km cancels algebraically. It neither estimates an actual mean voyage nor converts an index into observed transit risk. Even with known distance, expected event counts and probability of any event differ.

## (h) Prior art

I searched web-indexed literature and public reports using Bermuda Triangle with AIS, traffic, ship losses, casualty rate, per voyage, Lloyd’s, and statistical analysis. [NOAA](https://oceanservice.noaa.gov/facts/bermudatri.html) gives a qualitative conclusion. The [Rebellion Research study](https://www.rebellionresearch.com/the-mystery-of-the-bermuda-triangle-a-scientific-analysis) already uses casualty data and proposes traffic integration as future work.

There is a direct counterexample to the broad priority claim. Tristan Hotham’s [31 October 2026 working paper](https://doi.org/10.5281/zenodo.23856868), confirmed through [DataCite](https://api.datacite.org/dois/10.5281/zenodo.23856868), and [public analysis](https://blog.tristanhotham.com/2026/10/31/lost-at-sea/) compare eight Triangle disappearances with 2.8 expected globally and 7.7 regionally using World Bank/IMF traffic. Its historical mixed catalogue and questionable modern denominator differ materially from MISLE freight/tank casualties. I found no peer-reviewed equivalent for this exact endpoint and design. This bounded search cannot establish priority. Cite both predecessors and narrow the claim.

## (i) Numerical and narrative reconciliation

I checked the nine §4.1 rows, all control rows, distance results, executive figures, methods numbers and README against the JSON, CSV and, where necessary, inputs. The printed RR, interval, percentile, count and verdict entries agree at displayed precision with their files where given. This includes the Poisson comparison, alpha, break-even factors 47.734 and 3.152, and all reported secondary A2 summaries. Break-even applies to a relative exposure multiplier with everything else fixed. The following discrepancies or missing qualifications matter.

* README omits the port exclusion beside the counts. With discs kept, T has **90** qualifying ship activities, including one ship activity coded Actual Total Loss [details redacted for release]. Across craft there are three locating rows coded Actual Total Loss and four E2 activities with discs kept. With discs removed, the sole E2 is one activity coded Actual Total Loss [details redacted for release]. “One” and “none” require the mask, extract and endpoint everywhere. The 360 box E2 events are composite activities, not 360 proven total losses.
* Of 21 locating events, 15 are Material Failure (Vessels), three flooding, one each fire, cargo damage and collision. The 15 have blank class/subclass detail. Engine predominance is unsupported. One Triangle record's waterway name contradicts its position [record details redacted for release]. Check discordant waterways. There are only 16 distinct nonmissing vessel IDs. The 18 US flags and loss details are recoverable from raw data but missing from results. REPORT §3 says “involving” a qualifying ship. Any-row service membership gives 599 activities across the units versus 566 by locating service. Use the latter definition explicitly. Replace column-wise groupby.first with whole-row selection for robustness. I found no service changes here.
* The 36 zero boxes have **centroids** at least 242.53 km out. The claim about entire boxes is too strong. Correct the 1,500 km span, “same years”, 2011 base and exposure terminology as above. REPORT omits the seventh band, 0 vs 1, RR 0 (0–58.89). Its all-vessel and E2 summary figures otherwise agree.
* A1’s 18.6 million global crop count is wrong. There are 90 million pixels, 23.365 million positive. Leisure exceeds 10^6 and oil/gas exceeds 10^5.5. The 17.9 million example is a neighbourhood maximum. “Nearly every coastal cell” depends on location. In a 0.5° square at 35.5° N, 75° W, only 4,816 of 9,612 positive cells exceed 10,000. The per-unit QA is global before disc removal. Preserve the historical amendment with a dated erratum.
* The archive size 86,475,911 and readme date and 2014/15 omissions 9,400/3,588 check out. Capture dates are encoded in the fetch URLs. The stated current 404 is not established by the package.
* **Passenger M1 matches the table but fails ML verification.** Reported alpha ≈ 5×10⁻²² reproduces Poisson, log likelihood −2,386.35. Multiple alternative starts converge near −364.06, alpha 7.45, RR 0.084 (0.005–1.309), versus reported 0.044 (0.026–0.074). The wide unit interval still dominates. Other eight M1 estimates reproduce. E2 M2 is NaN despite a converged alternative fit of 1.44 (0.15–14.15). C2 NaNs likewise break strict JSON. Show convergence, likelihood and boundary diagnostics. Avoid blanket warning suppression and use null with a reason. Avoid printing positive limits as 0.00. The five-year sensitivity’s factor 12 changes the intercept only.
* I inspected both PNGs. Figure 1 clearly shows the coastal concentration and offshore zeros. It colours uncut polygons and divides 12-year counts by **mean annual** exposure, unlike the model’s cumulative offset. Mask the discs and clarify the factor of 12. Figure 2 displays all seven bands but plots zero as 0.01 and clips the second lower limit of 0.00363. Mark truncation and the zero explicitly.

## (j) Release and replication

No obvious embedded machine paths, credentials, personal names of casualties or vessel-name fields in the tracked analytical release. Raw USCG files contain identifiers and vessel names. Keep raw inputs and the audit directory outside the release. The two derived event tables retain exact timestamps, locations and linkable activity IDs across a much wider population than analysed. Prefer aggregate counts, code for local reconstruction and a disclosure review. No need to publish a vessel list.

The licence descriptions are compatible with [US federal authorship under 17 USC §105](https://www.law.cornell.edu/uscode/text/17/105), [KNB’s CC0 dedication](https://knb.ecoinformatics.org/knb/d1/mn/v2/object/doi:10.5063/F1NZ85ZN), [World Bank CC BY 4.0](https://datacatalog.worldbank.org/search/dataset/0037580/global-shipping-traffic-density) and [Natural Earth public domain](https://www.naturalearthdata.com/about/). Scope the project licence to original contributions. Link the [attribution licence](https://creativecommons.org/licenses/by/4.0/), source, version and modifications. US government status does not clear third-party matter or privacy concerns.

**Fresh checkout fails by inspection.** The ignored `data_raw/` must exist before `fetch.sh` changes directory. Its Halpern subdirectory and essential `manifest.txt` are untracked. The helper can report BAD and still exit successfully. Create directories, track the manifest outside ignored inputs, fail on HTTP/hash errors and test a clean build. Skip ZIP downloads when verified crops exist. Include Natural Earth attribute/projection sidecars in integrity checks. Document extraction dependencies and check scientific array content separately from compression-dependent TIFF hashes. README and REPORT point to absent `GIT_HISTORY_WORKING_REPO.txt`, and README points to absent `referee/`. The working tree already lacked HEAD’s editorial `README.md.cuts`. Resolve release contents and avoid claims of completed review before it is supplied.

## Required fixes

FATAL denotes a misleading release or invalid main interpretation. These defects can be addressed by narrowing the paper without changing the registered result.

1. **FATAL** — Reframe the title, abstract, README, figures and conclusions around recorded activities per intensity index, the inconclusive frozen test and failed gate. Remove the twofold risk bound, ordinary-water claims and asserted coverage explanation. A per-ship risk paper requires validated repeat-passage exposure and comparable ascertainment.
2. **FATAL** — Report the excluded port losses, residual harbour dominance, band heterogeneity, influence checks and flag uncertainty alongside any A2 result. Correct the engine and Hatteras claims. Keep A2 exploratory and do not rescore controls.
3. **NON-FATAL** — Correct the novelty claim and cite Hotham and the earlier casualty analysis. Document the local timing evidence, A1 rationale, smoothing and raw-layer evidence without certifying unobserved actions.
4. **NON-FATAL** — Correct the passenger fit, missing M2 and C2 diagnostics, X2 windows, domain discrepancy, numerical wording, plots and machine-readable output. Add sensitivity to incomplete years and questionable positions. Retain original outputs with versioned corrections.
5. **NON-FATAL** — Repair clean-checkout reproduction and documentation, supply attribution and minimise linkable event data before distribution.

VERDICT: REVISE
