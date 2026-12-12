# Recorded ship casualties per unit of shipping intensity: the Bermuda Triangle against nearby ocean (US Coast Guard records, 2002–2013)

## 1. Question and answer

**Question asked.** Per ship that sails through it, is the Bermuda Triangle (Miami – San Juan – Bermuda) more dangerous than comparable ocean?

**What these data can measure.** Not risk per ship. They measure **recorded** casualty activities (US Coast Guard MISLE, freight and tank ships)
divided by a **shipping-intensity index** (Halpern et al. 2019). The index is built from ship tracks that count a vessel once per cell it
crosses (as described for Walbridge's method), so repeat services are under-weighted, and it is smoothed in time (§2). How completely MISLE
records casualties may vary with distance from US land and by flag; recorded rates cannot identify it, and we have no measure of it. A ratio of
these two quantities is not a ratio of risks.

**Pre-registered answer: INCONCLUSIVE. Method gate: not validated.**
- Two of three positive controls failed (§5). Under the rule frozen in `FREEZE.txt`, the result below is therefore not a headline finding.
- Primary rate ratio, Triangle / 79 equal-area comparison boxes: 0.48. The conservative 95% CI (the wider of two frozen fits) is
  **0.02 to 12.5**. The interval contains 1, and it contains large excesses and large deficits.
- Every frozen sensitivity row is also INCONCLUSIVE under the same M1/M1u rule (§4.1). The frozen M2 robustness model (2.89 [1.06, 7.87])
  and a Poisson fit (0.26 [0.17, 0.41]) exclude 1 in opposite directions; neither is the decision model.
- These data cannot tell whether the Triangle is more or less dangerous per ship than nearby ocean, and they cannot rule out a twofold or larger
  excess in true risk.

**Descriptive facts, with their definitions** (port-approach discs removed unless stated; MISLE extract of 2015-07-06; years 2002–13). An
activity's locating row is its earliest casualty-role row with a valid western position, ties broken by file order:
- 21 recorded freight/tank-ship casualty activities inside the Triangle, against 545 in the 79 boxes. 18 of the 21 locating vessels are US-flag
  (boxes: 214 of 545). The 21 involve 16 distinct non-missing vessel IDs.
- Event type of the 21: Material Failure (Vessels) 15, with no further class or subclass coded; Flooding 3; Fire 1; Damage to Cargo 1;
  Collision 1.
- With port-approach discs kept, the Triangle has 90 such activities, one of them coded Actual Total Loss. Across all vessel types with discs
  kept: 4 loss-type (E2) activities and 3 locating rows coded Actual Total Loss.
- With discs removed, the Triangle has one E2 activity across all vessel types (coded Actual Total Loss).
- The comparison boxes have 360 E2 activities across all vessel types. E2 is a composite: any row of the activity, for any vessel, with status
  Actual Total Loss or Total Constructive Loss (salvaged or unsalvaged), or any qualifying casualty event that is a sinking, capsize or
  abandonment. These are not 360 confirmed total losses.

## 2. Data

| Role | Source | Years | Notes |
|---|---|---|---|
| Casualties | USCG MISLE "Marine Casualty and Pollution Data for Researchers", `MisleVslEvents` (extract of 2015-07-06) | 2002–2013 | Internet Archive capture (capture date in the URL in `src/fetch.sh`; 86,475,911 bytes; SHA-256 in `data_raw_SHA256SUMS`). The readme lists 9,400 (2014) and 3,588 (2015) vessel events still open and withheld, so 2014–15 are excluded. It also lists 1,406 withheld for 2013 and 421 for 2012; §4.1 drops 2013 as a check (withholding persists in 2012). |
| Exposure (primary) | Halpern et al. 2019 (dataset creator M. Frazier), shipping stressor, KNB [doi:10.5063/F1NZ85ZN](https://doi.org/10.5063/F1NZ85ZN), CC0 | 2003–2013 annual | A static fine-scale track layer (Walbridge: satellite AIS, mostly 2011, plus VOS ship reports) multiplied by coarse 1°×2° factors from Tournadre's altimeter ship detections, smoothed over 3 years relative to a 2009–13 mean and gap-filled. ~934 m equal-area cells. The files hold log(x+1); we back-transform with expm1 (amendment A1). |
| Exposure (planned, rejected) | World Bank / IMF Global Shipping Traffic Density v5, CC BY 4.0 | 2015–21 | Rejected before any spatial outcome was computed (A1 and its erratum; `results/wb_density_qa.json`). |
| Geography | Natural Earth 10m land and countries | — | Public domain. |

**What the exposure index is.** Walbridge's method, as described (thesis §2.5.3), counts a vessel once in each cell it crosses, so a ship that
passes the same cell many times counts about once. We have not confirmed that this convention carried over unchanged to the exact production
layer. The fine pattern is dominated by 2011 and voluntary ship reports; only the coarse altimeter factors change by
year. So the index cannot follow route shifts, seasons, or local changes, and it is not vessel-km or transits. It is a relative intensity index.
The frozen plan's "per vessel-km" and "per standardised transit" forms (FREEZE §5) multiply the same index by the same constant, so they give
the same ratio and add no information.

**Year handling.** The frozen plan used 2015–21 AIS rasters against 2002–13 casualties. After A1 the index is year-matched: the mean of
(2003, 2003, 2004, …, 2013), with the 2003 layer standing in for 2002. Break-even, as relative offset multipliers with all else fixed: for the
conservative CI's lower bound to exceed 1, the Triangle's offset relative to the boxes would have to be 48× too high; for the point estimate to
reach 1.5, 3.2× too high. These are not bounds on shares or on passage risk.

### 2.1 The World Bank/IMF rasters (amendment A1, with the erratum in `FREEZE_AMENDMENTS.txt`)
- The catalogue describes the values as hourly AIS position counts. In the global and commercial layers, ≥99.9998% of each unit's sum (units
  before port-disc removal) comes from cells above 10,000 (a second mode reaching 10^8 per 0.005° cell), often as isolated pixels among 0/1 cells in open ocean. A 0.1° neighbourhood at
  28° N 70° W holds a pixel of 17,909,033 (about 2,000 years of hourly positions for one ship).
- In the leisure and oil & gas layers, horizontally adjacent high pixels increase by exactly one eastward 74% and 70% of the time (referee's
  check). The global layer equals the sum of the five class layers.
- So the second mode is implausible as position counts, and it looks like an index or encoding problem. We have not established the cause. The
  passenger layer lacks this pattern (only 7% of its positive sum is above 10,000) and is used only as an exploratory denominator (§4.1).

## 3. Design (frozen in `FREEZE.txt`, commit 6244afc)

- **Triangle:** geodesic Miami–San Juan–Bermuda (area 1,145,170 km², perimeter 4,868 km), minus land and port discs. The remaining water lies
  about 12 to 1,192 km from US land (US includes Puerto Rico and the US Virgin Islands); its outline centroid is 859 km out.
- **Comparison boxes:** 79 squares of 300 km × 300 km on a Lambert azimuthal equal-area grid, each fully outside the Triangle, ≥50% ocean,
  with its centre within 1,000 km of US land. The 1,000 km catchment is a design choice, not a documented MISLE coverage limit. The domain test
  in `src/geometry.py` joins four projected corners with straight lines; a literal geographic test adds one zero-event box (24.03° N, 97.32° W).
  The referee computed M1 0.477 and M1u 0.515 (0.021–12.64) with it. The frozen 79 are kept.
- **Port approaches:** 25 km discs around 26 named ports, removed from every unit in the primary analysis.
- **Primary endpoint (after A1):** marine-casualty activities whose locating row (earliest casualty-role row, environmental-damage events excluded, valid western position) has vessel service
  Freight Ship or Tank Ship. Secondary: all vessels (E1-all); loss-type activities (E2).
- **Transit form:** for isotropic random lines, the mean chord πA/P is 739 km for the Triangle and 236 km for a box; FREEZE uses it only to
  standardise, so it does not estimate real voyages.
- **Rate model:** NB2 GLM with season terms and a Triangle indicator, offset = log exposure (M1), plus a unit-level NB2 fit (M1u). The verdict
  uses the wider interval. This envelope is a decision convention: neither fit accounts for spatial correlation or systematic error.
- **Verdict bars:** ELEVATED (lower bound > 1 and RR ≥ 1.5), MILDLY ELEVATED, LOWER (upper < 1), NO DETECTABLE EXCESS (contains 1, upper < 2),
  INCONCLUSIVE (contains 1, upper ≥ 2).

**Timing.** The design was frozen locally and, according to the authors, amended (A1) before outcome inspection. All commits are unsigned and local (`GIT_HISTORY_WORKING_REPO.txt`). The order is: freeze 13:05; A1 13:12 and 13:14; first
committed control results 13:23; main results with the post-outcome A2 specification 13:25; A2 results 13:39; A3 and the round-1 revision 14:13 and 14:16 (12 December 2026,
UTC−5). This
order supports the declared sequence relative to committed results, but it cannot prove what was viewed or run when. A1 was written before any
spatial outcome was computed, but after event assignment code existed and overall event counts had been printed. It changed the endpoint
materially (to freight/tank locating vessels), and it is labelled as such.

## 4. Results (frozen analysis)

### 4.1 Primary and sensitivities (`results/main.json`; post-outcome A3 rows from `results/a3_checks.json`)

| Analysis | n Triangle | n boxes | RR (M1) | M1 95% CI | Conservative CI | Verdict |
|---|---|---|---|---|---|---|
| **Primary, freight/tank ships** | 21 | 545 | 0.48 | 0.09–2.62 | **0.02–12.5** | INCONCLUSIVE |
| All vessels (E1-all) | 52 | 4,665 | 0.15 | 0.01–1.79 | 0.002–10.4 | INCONCLUSIVE |
| Loss-type activities (E2) | 1 | 360 | 0.03 | 0.001–0.89 | 0.0001–16.2 | INCONCLUSIVE |
| Years 2009–13 only | 11 | 219 | 0.49 | 0.08–3.18 | 0.02–13.1 | INCONCLUSIVE |
| Port approaches kept | 90 | 719 | 1.65 | 0.27–10.0 | 0.06–55.8 | INCONCLUSIVE |
| Longitude sign flipped | 29 | 559 | 0.62 | 0.12–3.09 | 0.04–12.1 | INCONCLUSIVE |
| 2011 base layer only (adjusted 2011 layer) | 21 | 545 | 0.42 | 0.07–2.45 | 0.02–12.1 | INCONCLUSIVE |
| Layer values not back-transformed | 21 | 545 | 0.29 | 0.03–3.00 | 0.004–17.9 | INCONCLUSIVE |
| Exploratory: WB passenger layer, 2015–21 | 14 | 1,552 | 0.08 | 0.005–1.31 | 0.0005–13.0 | INCONCLUSIVE |
| *Post-outcome (A3):* 2013 events dropped, exposure unchanged | 21 | 501 | 0.52 | 0.09–3.09 | 0.02–13.7 | INCONCLUSIVE |
| *Post-outcome (A3):* 2013 dropped, 2013 layer dropped too | 21 | 501 | 0.54 | 0.09–3.17 | 0.02–14.0 | INCONCLUSIVE |
| *Post-outcome (A3):* potential position discrepancies removed | 19 | 539 | 0.44 | 0.08–2.49 | 0.02–11.5 | INCONCLUSIVE |

- A Poisson fit gives 0.26 [0.17, 0.41] for the primary. It is not used: box-to-box variation is far beyond Poisson (NB α ≈ 2.8).
- The passenger row was 0.04 [0.03, 0.07] in v1, a fit stuck at the Poisson boundary. It was refitted with several optimisers and starting
  dispersions (α 7.45). v1 outputs are kept as `results/*_v1.json`.
- The position check flags 41 activities in the units whose MISLE waterway name may contradict their coordinates (another ocean, or an
  inshore-type name more than 50 km from land; a name like "bay" can also describe open water legitimately). Two are Triangle ship events.
  v1 of this check (46 flagged, 19/537) read the waterway from the first raw row rather than the locating row; v2 uses the locating row
  (`results/a3_checks_v1.json` kept). The locating rows reproduce the event table exactly (activities, service, positions).
- Ranked by rate, the Triangle sits above 50 of the 79 boxes (63%). With 36 boxes at zero (all with centres ≥242.5 km from US land), this rank
  is descriptive only.

### 4.2 Why the intervals are so wide
- Recorded ship-casualty rates per unit index vary by orders of magnitude between boxes (`results/fig1_rate_map.png`).
- They are highest in coastal and harbour boxes, and 36 boxes have none in 12 years.
- One box, B037 (New York Harbor and its approaches beyond the port disc), holds 291 of the 545 comparison events (Newark Bay 74, Upper Bay 45,
  Arthur Kill 43, Kill Van Kull 40).
- A single large polygon cannot be pinned down against that much variation.

### 4.3 The M2 robustness model
- M2 adds log distance from each unit's centroid to US land, and the share of the unit within 200 nm of US land. It gives RR **2.89 [1.06, 7.87]**.
- For the Triangle, a single centroid distance (859 km) is a poor summary: 20 of its 21 events lie nearer than the centroid, and an approximate
  exposure-weighted distance is about 549 km (band midpoints, with the last band truncated at the Triangle's 1,192 km maximum; literal
  midpoints give 561 km).
- That may explain part of M2, but it is not established. M2 is one frozen robustness model; it does not change the frozen verdict.

## 5. Positive controls (`results/controls.json`, run before the main analysis)

| Control | Primary endpoint (ships) | All vessels | Frozen result |
|---|---|---|---|
| C1 Cape Hatteras box elevated vs neighbours | H 13 vs N 154 + S 6; RR 0.15 [0.08, 0.26] | RR 2.55 [2.29, 2.84] | **FAIL** |
| C2 hurricane season (Jun–Nov) > winter (Dec–Feb) in the Triangle | 8 vs 3; RR 1.32, frozen NB Wald test undefined (α at the Poisson boundary, ~4×10⁻⁸); supplementary exact [0.32, 7.70], p = 0.48 | 23 vs 9; NB Wald 1.26 [0.58, 2.72], p = 0.28 | **FAIL** |
| C3 port approaches elevated | RR 55.0 [49.3, 61.5] | RR 28.5 [27.3, 29.8] | **PASS** |

**Gate: method not validated.** The controls are not rescored. What each one shows:
- **C1** (ship contrast). The frozen 100 km coastal strip put lower Chesapeake Bay into the northern neighbour, and much of Hampton Roads lies outside the port
  disc: N includes 50 Elizabeth River, 20 James River and 17 Chesapeake Bay ship activities.
  - An exploratory re-run on open coast (X2: 5–100 km offshore, bays and sounds removed) also did not detect an elevated Hatteras rate.
    Ships: 6 vs 23 + 4, RR 0.44 [0.15, 1.09]. All vessels: 0.93 [0.66, 1.30].
  - X2 also removes the first 5 km, where shoals are. In these records Hatteras was not detected as elevated. These data cannot separate hazard
    from reporting, route mix or denominator error, and they say nothing about earlier centuries.
- **C2.** The offset is calendar days (2,196 vs 1,083); there is no monthly traffic exposure. 11 ship events in the months compared. Even 10 of 11 in hurricane season would give p = 0.078; conditional power at a true RR of 2 is
  about 9%.
- **C3.** The pipeline detects a large contrast at port approaches (55× per unit index). That contrast mixes hazard, manoeuvring, stationary
  casualties, reporting and exposure error, and it includes port water outside the study units, so it cannot validate an offshore comparison.

## 6. Exploratory: distance-band comparison (amendment A2, post-outcome; A3 influence checks)

Specified after the frozen result was seen and before it was run. It does not change the verdict or the gate.

- **Method:** split the Triangle and every box into bands of distance to US land and compare within bands (`results/a2_strata.json`,
  `results/fig2_distance_bands.png`).
- **Ship casualties, by band** (Triangle vs boxes; US-flag counts in brackets):

| km | Triangle | Boxes | RR (unadjusted 95% CI) |
|---|---|---|---|
| 0–50 | 2 (1) | 365 (97) | 0.13 |
| 50–150 | 1 (0) | 83 (49) | 0.15 |
| 150–300 | 3 (3) | 46 (32) | 0.67 |
| 300–500 | 3 (3) | 28 (16) | 0.81 |
| 500–750 | 9 (8) | 17 (16) | 2.65 [1.04, 6.28] |
| 750–1000 | 3 (3) | 5 (4) | 2.48 [0.38, 12.7] |
| 1000–1600 | 0 | 1 (0) | 0 [0, 58.9] |

- **Pooled:** Mantel–Haenszel 0.56 [0.35, 0.88]; NB with band effects 0.88 [0.37, 2.09].
- **The bands disagree:** the test for a common ratio gives deviance 26.0 on 6 df (nominal p = 0.0002; cells are sparse and not independent).
  A single pooled ratio is a poor summary.
- **Influence checks (A3):**
  - B037 supplies 281 of the 365 comparison events in the nearest band. Without it: MH 0.79 [0.50, 1.26], NB 0.91 [0.41, 2.04].
  - Bands ≥150 km only: MH 1.32 [0.79, 2.22], NB 1.33 [0.53, 3.37].
  - The pooled answer depends on comparator choice. These checks are not preferred estimates.
- **Flag.** At ≥500 km, 11 of 12 recorded Triangle ship events and 20 of 23 box events are US-flag. Without flag-specific traffic we cannot
  tell whether the rising band pattern reflects hazard, a different flag mix, or different recording. If, say, the Triangle's offshore water were
  recorded half as completely as the boxes' (with true exposure comparable and all else fixed), the true ratio would be double the observed one.
  So no upper bound on true risk follows from these numbers.
- **All vessels:** MH 0.19 [0.15, 0.26], NB 0.68 [0.25, 1.88]. **E2:** MH 0.05 [0.01, 0.35].

## 7. Limitations

- **Ascertainment.** MISLE covers closed US investigations. Recording outside US waters depends on flag, jurisdiction and event type, and we do
  not know it for the Triangle or the boxes. This is the main limit on any Triangle comparison with these data.
- **Denominator.** An intensity index, not passages or distance (§2). Satellite AIS can undercount in dense coastal traffic (which would
  depress coastal exposure and the Triangle ratio), and sparse offshore reception can do the reverse. The index is a mixed-fleet index of
  incomplete coverage; the numerator is freight and tank ships.
- **Numerator.** 21 ship events in the Triangle, 16 distinct vessel IDs, 15 coded only as Material Failure. Two positions are doubtful (§4.1).
  Event-level records are not released (§9).
- **Dependence.** Seasons within a unit, repeat vessels and spatially correlated errors are not modelled; one region is treated.
- **Not tested** (dropped, as stated in FREEZE): NOAA wrecks, aircraft.

## 8. Prior work and what is new

See `PRIOR_ART.md`.
- NOAA's position is qualitative.
- A Rebellion Research analysis used casualty data and proposed adding traffic as future work.
- T. Hotham's working paper (31 October 2026, [doi:10.5281/zenodo.23856868](https://doi.org/10.5281/zenodo.23856868)) compares eight Triangle
  disappearances with expectations from World Bank/IMF traffic.

What this adds, within a bounded search:
- a pre-registered comparison of modern recorded freight/tank-ship casualties (MISLE 2002–13) per shipping-intensity index, Triangle against 79
  equal-area boxes, with positive controls reported as they came out;
- checks showing the World Bank/IMF density layers' second mode is implausible as position counts, which matters for any study using them as a
  denominator;
- the failed controls themselves, including Cape Hatteras not being detected as elevated for freight/tank ships per unit index in these records (for all vessels it was).

## 9. Reproduce, data and licences

    ./run_all.sh     # fetch (MISLE via the Internet Archive, Halpern via KNB, Natural Earth), build, controls, main, A2, A3, figures

- Python 3.12, `requirements.txt`; heavy steps run at nice 15, peak memory ~10 GB.
- `src/fetch.sh` checks the files listed in `data_raw_SHA256SUMS` and `src/halpern_manifest.txt` and stops on a mismatch. TIFF hashes depend
  on compression, and a partial earlier download can leave a rerun stuck at verification: start from an empty `data_raw/` if so. Needs uv,
  curl, shasum, unzip with ZIP64 support and ~30 GB of temporary space for the World Bank archives.
- The working repository's commit log, with times, is `GIT_HISTORY_WORKING_REPO.txt`. Referee reports and responses are in `referee/`.
- **Event-level data are not released.** `src/build.py` rebuilds them locally from the public MISLE file. The release carries aggregates only:
  `data/exposure.csv`, `results/unit_totals_primary.csv`, `results/a2_pieces.csv` and the JSON results.
- **Sources and licences:**
  - MISLE is a US government work (17 USC §105).
  - Halpern et al. 2019 (dataset creator Melanie Frazier) is CC0 (KNB doi:10.5063/F1NZ85ZN).
  - World Bank/IMF [Global Shipping Traffic Density](https://datacatalog.worldbank.org/search/dataset/0037580/global-shipping-traffic-density)
    is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Used for QA and one exploratory row, cropped to 5–50° N, 100–50° W. Regional
    sums derived from it are distributed in `data/exposure.csv`; the source rasters are not. Its `hours`/`km` columns there are rejected proxies.
  - Natural Earth is public domain.
- This repository's licence (CC-BY-4.0) covers its original code, text and derived tables.

AI agents (Claude) did the analysis; I directed it. An AI referee checked it in a clean room over three rounds (`referee/`); a redaction requested in round 3 was made afterwards and not
re-checked by the referee. It is not peer-reviewed.
