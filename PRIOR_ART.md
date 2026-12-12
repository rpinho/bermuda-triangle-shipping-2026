# Prior art: traffic-normalised Bermuda Triangle loss and casualty rates

Searched 2026-12-12 (our web search, the wow-scout card's search of the same day, and the blind referee's search in round 1).
"We did not find" is not proof of absence.

## Closest work

- **Hotham, T. (31 Oct 2026), "Lost at Sea: Famous Disappearances Tested against Shipping Traffic", Zenodo working paper,
  [doi:10.5281/zenodo.23856868](https://doi.org/10.5281/zenodo.23856868); code and data at
  [github.com/Tristan-Hotham/lost-at-sea](https://github.com/Tristan-Hotham/lost-at-sea).**
  - Builds a catalogue of 673 famous disappearances from Wikipedia lists and places 472 at sea.
  - Compares 27 sea areas with the World Bank/IMF AIS density (2015–21) and 17,224 positioned wrecks.
  - Finds 8 placed disappearances in the Triangle against 2.8 expected from traffic (2.9×, 95% interval 1.2–5.6). Its four neighbouring
    seas show the same excess (2.7×), and within that group the Triangle holds its share (8 against 7.7).
  - This is the first traffic-normalised test of the Triangle we know of. Its endpoint (famous disappearances) and denominator (World Bank/IMF
    density) differ from ours. Our test is inconclusive and cannot decide whether an excess exists, so it neither agrees nor disagrees with his.
- **Rebellion Research, "The Mystery of the Bermuda Triangle: A Scientific Analysis" (online article, undated).**
  - Uses the same USCG "Marine Casualty and Pollution Data for Researchers" records (and NTSB aviation data).
  - Maps Triangle incidents and compares their cause mix with elsewhere.
  - Names traffic normalisation as the next step, but found no open traffic data.

## Earlier and qualitative

- **Kusche, L. D. (1975), *The Bermuda Triangle Mystery: Solved*.** Case-by-case re-investigation of the famous losses. No rate.
- **Lloyd's of London and the US Coast Guard** are widely quoted (e.g. on Wikipedia) as saying the area has no higher loss rate than other
  busy ocean. NOAA's Ocean Service ([Ocean Facts](https://oceanservice.noaa.gov/facts/bermudatri.html)) says the same in words.
  We found no published table or method behind these statements.
- **WWF (2013), most dangerous shipping waters.** Ranked by raw loss counts. The Triangle is not on the list. No traffic normalisation.
- **Forum and blog sketches** (e.g. a PhysicsForums thread). These argue that counts track traffic, with no traffic data.
- **Methods literature** pairing accident records with AIS traffic in grid cells (UK ports, Shenzhen, global hot-spot studies). None applies
  it to the Triangle.

## What this repository adds, narrowly

1. **Official casualty records, not famous disappearances.** 12 years of USCG investigations (2002–13) for freight and tank ships.
2. **An exposure close to the casualty years.** The Halpern et al. 2019 annual shipping-intensity layers (2003–13, with 2003 standing in for
   2002), not the 2015–21 AIS density. It is a smoothed intensity index, not passages.
3. **A pre-registered design** with positive controls and a frozen verdict, published with its failures.
4. **A data-quality finding about the World Bank/IMF density rasters** (`FREEZE_AMENDMENTS.txt` A1, `results/wb_density_qa.json`).
   - Almost all of their sum sits in a second mode of values that are implausible as hourly position counts.
   - In leisure and oil-and-gas, adjacent high pixels often increase by exactly one, which looks like an index or encoding, not counts.
   - Hotham's traffic index sums the raw values of the global layer's 0.08° overview, so it is weighted by that mode. His "lanes" check
     counts pixels of at least 1,000, and in these rasters almost all such pixels are second-mode pixels. We have not re-run his analysis
     and make no claim about how much it would change.

## Sources checked

- https://doi.org/10.5281/zenodo.23856868 and https://github.com/Tristan-Hotham/lost-at-sea (code/02_traffic.py)
- https://www.rebellionresearch.com/the-mystery-of-the-bermuda-triangle-a-scientific-analysis
- https://oceanservice.noaa.gov/facts/bermudatri.html
- https://en.wikipedia.org/wiki/Bermuda_Triangle (Lloyd's, USCG, WWF 2013 summaries)
- https://www.physicsforums.com/threads/statistics-of-the-bermuda-triangle.92227
- https://researchonline.ljmu.ac.uk/id/eprint/17374/ (GIS analysis of global maritime accident spatial patterns)
- https://eprints.soton.ac.uk/452357/ (incident-rate framework from traffic and accident databases)
