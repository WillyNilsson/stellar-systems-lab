# Stellar systems lab

**Research snapshot · 26 December 2026 UTC.** Public observations of rare stellar systems, with positive results, failed tests and corrections. This is exploratory, AI-assisted work. No system here is claimed as a first discovery.

**[Zenodo v1.1.0](https://doi.org/10.5281/zenodo.25645229)** · [Baseline v1.0.0](https://doi.org/10.5281/zenodo.25644941) · [All archived versions](https://doi.org/10.5281/zenodo.25644940) · [Test plan](reports/test-plan.md)

## [Three draft papers](papers/)

Read the [carbon dwarf](papers/01-carbon/Carbon-dwarf.pdf), [eclipse timing](papers/02-clocks/Eclipse-timing.pdf) and [Gaia search](papers/03-survey/Gaia-search.pdf) manuscripts. These author drafts have not been submitted to a journal.

## Follow-up results

* [Orbit and light tests](reports/challenges.md). The carbon neighbour clears the full drift test and fails the early one. A white dwarf and a more complex hierarchy remain possible for the carbon star.
* [Timing and velocities](reports/secondary-tests.md). TIC 45523745 has the most consistent timing confirmation. The tentative systemic velocity of TIC 89062610 loses to a stationary template on withheld visits.
* [Updated sky counts](survey/follow-up.md). Of 96 candidate pairs, 81 have a previous entry in at least one of two pair catalogues. Of 35 passing stricter cuts, 31 have such an entry.
* [Three quick offline replays](reports/verification.md) accompany the full research scripts.

## What held up

| Question | Working assessment | Strongest evidence and main limitation |
|---|---|---|
| [Are TIC 89062612 and 89062610 one system?](reports/VLT-105.md) | Two distinct eclipsing sources. Binding plausible. | [Two separate eclipse patterns](reports/resolved-pairs.md) and matching sky motion. Four VLT exposures show the first binary's lines moving as predicted. A precise relative velocity is missing. |
| [Does ES 1056 contain five stars?](reports/ES-1056.md) | Possible triple plus binary. | The 6.63-day pair shows a much larger 1,121-day motion. The relative position test is strong. The [velocity test depends on scan direction](reports/orbit-checks.md). |
| [Is the carbon dwarf in a four-star system?](reports/carbon-pair.md) | Astrometric 2+2 candidate. | Both stars show astrometric motion. The neighbour's period is less secure. This pair already appears as candidate 591 in [Islam's catalogue](https://doi.org/10.5281/zenodo.25563402). |
| [Is TIC 45523745 a triple?](reports/eclipse-timing.md) | Strong timing support for a triple. | The Gaia orbit predicts eclipse timing in TESS. Gaia had already identified multiple components. The wide neighbour has a conflicting reported velocity. |
| [What is the original red star?](reports/Findings.md) | Orbital motion likely. Specific chemistry unresolved. | The mass depends strongly on the orbit and light model. [32 Gaia spectra](reports/original-RVS.md) yielded no trustworthy velocity. The dwarf S hypothesis has no secure spectral confirmation. |

No calibrated probability of binding or of a particular companion type has been established. Working confidence ranges in earlier commits were subjective and are superseded. Refits of the same observations share evidence.

## Citation and licenses

Willy Nilsson (2026), *Stellar systems lab*, [releases](https://github.com/WillyNilsson/stellar-systems-lab/releases). Cite the particular version or commit you used and the underlying [surveys and prior catalogues](SOURCES.md). Public release documents these analyses and their limitations. It does not establish priority for previously catalogued stars or systems.

Original software and its operating instructions are under the [MIT license](LICENSE). Original scientific reports, result tables and figures are by Willy Nilsson under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party data, excerpts and credits retain their own terms throughout the repository. No rights in the underlying observations are granted by the project.

## What the archive search added

The [all-sky search](survey/README.md) traced 2,392,500 distinct Gaia eclipse candidates and found 96 pairs passing the tighter criteria with distinct periods. Fifty-nine match the 5 kpc catalogue by position and 22 further pairs match Gaia resolved-pair solutions by ID. The [older SuperWASP light curves](reports/superwasp.md) support both short periods of ES 1056. Their precision was inadequate to verify a fifth star.

The [carbon dwarf](reports/carbon-pair.md) is the only exact source-ID overlap between 925 candidate four-star systems and a separate table of 43,574 carbon candidates. The [companion light test](reports/carbon-mass.md) is consistent with a white dwarf. We recovered [two separate Roman infrared spectra](reports/roman.md). A commissioning exposure and approximate wavelength scale limit their interpretation.

![Roman commissioning data and the two extracted traces](figures/roman-pair.png)

## Records and reproduction

* [Findings and corrections in order](LOG.md) and [archive sources](SOURCES.md)
* [Original red star archive checks](reports/original-archives.md), [orbital prediction tests](reports/original-predictions.md) and [correction to the first carbon-triple candidate](reports/carbon-triple.md)
* [Verification results](reports/verification.md), [reproduction guide](analysis/README.md), [small input manifest](data/provenance.csv) and [test outputs](data/results/)
* The large [Roman](data/roman-raw.csv), [ESO](data/giraffe-raw.csv) and [TESS](data/tess-sources.csv) originals remain at their archives. Detector cutouts and reduced measurements are bundled here.

## Identifier index

The row numbers are internal file labels. Use Gaia IDs to locate each object in the public archives.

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
