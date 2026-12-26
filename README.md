# Stellar systems lab

An observing notebook built from public survey data. This is exploratory, AI-assisted work. The aim is to find stellar systems whose architecture can be tested using measurements already in the archives. Claims of priority need separate checks.

## Where to start

* [A carbon dwarf in a possible four-star system](reports/carbon-pair.md)
* [Correction and follow-up on the first candidate](reports/carbon-triple.md)

* [Findings and corrections](LOG.md) records supporting evidence, challenges, and what changed.
* [Source index](SOURCES.md) links to the surveys and tables.
* [Initial measurements](data/results/) include the orbit fits, eclipse timings and velocity tests. The candidate numbers used in filenames are local row labels. Use the Gaia identifiers below to find each star.

| Local row | Gaia source IDs | Working interpretation |
|---|---|---|
| 86 | 406105650512072064 and 406105650514254080 | ES 1056, a possible five-star system. One pair has two resolved velocity components. |
| 96 | 5316825163457537024 and 5316819287942275072 | Strong evidence for a triple near a second binary. The larger association remains uncertain. |
| 105 | 5081507306911690624 and 5081507306913169664 | Two spatially resolved eclipsing binaries with similar sky motions. |
| 94 | 6223509321026759680 and 6223509321026759808 | Another pair of eclipse clocks on separate sources. |
| 200 | 281118941103870336 and 281118945399568896 | Two nearby short-period binaries in a known visual double. |
| Carbon pair C1 | 1406625501955834368 and 1406625536315572608 | A FAST-confirmed carbon dwarf in a possible four-star system. |
| Carbon candidate | 5746989086150710656 and 5746989086150707200 | Likely hierarchical system. **The wide pair is already catalogued.** |
| Original red star | 987859623590422784 | An orbit is well supported. The chemistry and companion type remain uncertain. |

No novelty claim follows from an unsuccessful name search. Two sources sharing sky motion and parallax need not be gravitationally bound. A Gaia catalogue fit and a refit of the same observations count as one data source.

## Repository practice

Record the result, its limits and its provenance together. Keep unsuccessful tests that change the interpretation. Link to large upstream archives, and include small tables, scripts and derived measurements for reproducibility. Do not commit credentials, personal correspondence or environment files.

## Analysis notes

* [Original red star and mass discrepancy](reports/Findings.md)
* [New narrow-band spectroscopy check](reports/original-RVS.md)
* [Reproduction guide](analysis/README.md) and [input manifest](data/provenance.csv)

* [ES 1056 and its velocity tests](reports/ES-1056.md)
* [TIC 45523745 and the independent eclipse timing test](reports/eclipse-timing.md)

* [Two independent eclipse periods and earlier observations](reports/resolved-pairs.md)

* [All-sky search, 96 pairs and 32 comparison skies](survey/README.md)

* [Four original VLT spectra of TIC 89062612](reports/VLT-105.md)
