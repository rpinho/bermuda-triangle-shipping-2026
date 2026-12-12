# The Bermuda Triangle per unit of shipping: a pre-registered test that came out inconclusive (US Coast Guard records, 2002–2013)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25134699.svg)](https://doi.org/10.5281/zenodo.25134699)

The question: per ship that sails through it, is the Bermuda Triangle more dangerous than comparable ocean?

We counted recorded freight and tank-ship casualties in US Coast Guard MISLE data, inside the Triangle and in 79 equal-area boxes around it.
Each count was divided by a published shipping-intensity index (Halpern et al. 2019; annual layers 2003–13, with 2003 standing in for 2002).
That index is not a count of passages: as its track method is described, it counts a vessel once per cell it crosses, and it is smoothed in
time. How completely the Coast Guard records casualties may also vary with distance from the US and by flag, and we can't measure that. So
this measures recorded casualties per unit of an index, not risk per ship.

## What we found

**Pre-registered (locally frozen) answer: INCONCLUSIVE. Method gate: not validated.**
- Rate ratio, Triangle / boxes: 0.48. The conservative 95% CI runs from **0.02 to 12.5**. Every frozen sensitivity row is also inconclusive
  under the same rule.
- Two of three positive controls failed (the expected Cape Hatteras excess and the expected hurricane-season excess were not detected for ships), so under our own frozen rule the method is not
  validated (`FREEZE.txt`, `REPORT.md` §5).
- These data cannot tell whether the Triangle is more or less dangerous per ship, and they cannot rule out a twofold or larger excess.

**What was recorded** (2002–13, port approaches removed unless stated):
- 21 freight/tank-ship casualties inside the Triangle, against 545 in the boxes. 18 of the 21 were US-flag ships (boxes: 214 of 545); 16
  distinct vessel IDs.
- 15 of the 21 are coded "Material Failure (Vessels)" with no further detail.
- With port approaches kept, the Triangle has 90, one of them coded as a total loss.
- With them removed, the only loss-type record inside the Triangle, across all vessel types, is one activity coded as a total loss.

**Exploratory comparison at matched distance from US land** (specified after the frozen result was seen):
- Pooled, the ratio is 0.56 [0.35, 0.88] (Mantel–Haenszel) or 0.88 [0.37, 2.09] (negative binomial).
- The distance bands disagree with each other: 0.13 near the coast, 2.65 [1.04, 6.28] at 500–750 km.
- One New York Harbor box holds 291 of the 545 comparison events (all bands). Without it the ratios are 0.79 and 0.91; using only bands ≥150 km they are
  1.32 and 1.33.
- So the answer depends on which ocean you compare with, and without flag-specific traffic it gives no bound on true risk.

## What this is and isn't

- **It is not peer-reviewed.** An AI referee checked it in a clean room over three rounds (see `referee/`). Its last round asked for one
  more redaction, which we made afterwards; the referee did not re-check that fix.
- **One frozen robustness model points the other way.** M2, which adjusts for distance using each area's centre, gives 2.89 [1.06, 7.87]. The
  Triangle's centre is 859 km from US land, but 20 of its 21 events are nearer than that. That may explain part of it; we don't know.
- **Cape Hatteras was not detected as elevated for freight/tank ships** per unit index in these records (for all vessels combined it was), also on open coast with the bays removed (0.44 [0.15, 1.09]).
  The data cannot separate hazard from reporting or from errors in the index.
- **The World Bank/IMF Global Shipping Traffic Density rasters failed our checks.** Almost all of their sum sits in values that are implausible
  as hourly position counts and look like an encoding problem; we have not established the cause. We switched to the Halpern et al. 2019
  shipping layers before inspecting any spatial outcome, by our account, and narrowed the endpoint to freight and tank ships at the same time (`FREEZE_AMENDMENTS.txt` A1 and its erratum, `results/wb_density_qa.json`).
- **Prior work:** NOAA's position is qualitative. A Rebellion Research analysis used casualty data. T. Hotham's 2026 working paper
  ([doi:10.5281/zenodo.23856868](https://doi.org/10.5281/zenodo.23856868)) compared eight disappearances with traffic-based expectations. See
  `PRIOR_ART.md`.

![Recorded ship casualties per unit index](results/fig1_rate_map.png)

## Files

- `REPORT.md`: the full write-up. `PRIOR_ART.md`: what exists.
- `FREEZE.txt`: pre-registration. `FREEZE_AMENDMENTS.txt`:
  - A1 (before spatial outcomes: denominator and endpoint, with a dated erratum);
  - A2 (post-outcome, exploratory);
  - A3 (referee-requested checks).
- `GIT_HISTORY_WORKING_REPO.txt`: the working repository's commit log, with times. Local and unsigned, so it shows order, not proof of what was
  seen when.
- `src/`, `run_all.sh`: full reproduction from public sources. `results/`: the model outputs and aggregate tables behind the report (a few
  descriptive counts, such as waterway names, come from the reproduction run).
- Event-level records are not included; `src/build.py` rebuilds them from the public MISLE file.
- `referee/`: referee reports and our responses.

## Credits

- **Data:**
  - US Coast Guard MISLE casualty data (2015 extract, via the Internet Archive; US government work);
  - Halpern et al. 2019 shipping layers ([KNB doi:10.5063/F1NZ85ZN](https://doi.org/10.5063/F1NZ85ZN), CC0), dataset creator Melanie Frazier; built on S. Walbridge's
    ship-track layer and J. Tournadre's altimeter ship counts;
  - World Bank/IMF Global Shipping Traffic Density ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); used for checks and one
    exploratory row, not redistributed);
  - Natural Earth (public domain).
- **How it was made:** AI agents (Claude) did the analysis; I directed it.

License: CC-BY-4.0 for this repository's original code, text and derived tables.
