# A carbon dwarf in a possible four-star system

**Best carbon lead** · Gaia 1406625501955834368 and 1406625536315572608, also TIC 219503670 and 219503667. A published optical classification, a spectrum of its neighbour, and two Gaia orbit solutions make this a particularly useful target for independent checks. The pair was already reported as a **candidate 2+2**. The particular point of interest here is the carbon classification of component A.

![Two astrometric fits and two observed spectra](../figures/carbon-pair.png)

[Roman infrared spectra of both stars](roman.md) add a separate observation of the two wide components. The inner companions remain unresolved.

## What is identified

**A, 2MASS J16245138+4504262.** [Roulston et al. (2025)](https://doi.org/10.3847/1538-4357/adba53) list a FAST observation on 2024 May 6 with visual score **5**, defined as a bona fide carbon star. Search [the original table](https://content.cld.iop.org/journals/0004-637X/982/2/184/revision1/apjadba53t2_mrt.txt) or [the local excerpt](../analysis/xp/fast-subset.txt) for 1406625501955834368. This is stronger than the XGBoost score of 0.999 and the random forest score of 0.67. The source has absolute G about +7.15 using its Gaia orbit parallax before correcting for extinction and parallax bias. Its luminosity supports a dwarf. The [public FAST HATS archive](https://oirsa.cfa.harvard.edu/hats/) covers 1994–2019. We used the paper's classification and did not independently inspect the 2024 FAST spectrum.

**B, 2MASS J16245217+4504346.** The [DESI DR1 bright-programme coadd](https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/sv3/bright/99/9994/) contains target 39633166985597561. Its reference ID equals 1406625536315572608 and the coordinates agree to 0.022 arcsec. Its classification is STAR, subtype K. The [stellar-parameter catalogue](https://data.desi.lbl.gov/public/dr1/vac/dr1/mws/iron/v1.0/rv_output/240520/healpix/sv3/bright/99/9994/) reports 4,002 K, log g 4.66 and [Fe/H] −0.41. A separate [spectroscopic pipeline](https://data.desi.lbl.gov/public/dr1/vac/dr1/mws/iron/v1.0/sp_output/230211/healpix/sv3/bright/99/9994/) returns 4,056 K and [Fe/H] −0.40, with log g 4.29. The combination supports a cool dwarf. The [usable spectrum and the flagged attempt](../analysis/ex/desi_c1b.csv) can be separated with the program column and the pixel masks. The 2021 [backup observation](https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/sv3/backup/99/9994/) at the same target coordinates displays a galaxy fit. It has zero accepted exposures, zero coadd exposure time, ZWARN 518 and no usable spectral samples. We rejected that classification.

## What the orbits establish

| Quantity | A · carbon dwarf | B · cool dwarf |
|---|---:|---:|
| [Gaia orbit A](https://gams-triage.org/object/1406625501955834368/) and [orbit B](https://gams-triage.org/object/1406625536315572608/), days | 1,272.8 ± 12.7 | 1,703 ± 119 |
| Published eccentricity | 0.022 | 0.389 |
| Orbital parallax in mas | 1.585 ± 0.030 | 1.620 ± 0.036 |
| Gaia photocentre semimajor axis in mas | 1.879 | 1.148 |
| Usable Gaia visits | 69 | 73 |
| Our full refit, days | 1,268 | 1,731 |
| Omit one two-day group at a time, days | 1,263–1,280 | 1,554–1,902 |
| RMS on last quarter with position, parallax and proper motion | 1.825 mas | 1.704 mas |
| RMS on last quarter with orbit | 0.238 mas | 0.465 mas |
| Median RMS leaving out one calendar year at a time, single source → orbit | 1.127 → 0.148 mas | 0.771 → 0.296 mas |

A shows a particularly stable orbit. B has strong evidence for curved motion and a plausible orbital fit. **The exact period for B is much less secure.** Fitting the first 54 visits alone runs into our 5,000-day search boundary. Holding out its earliest quarter gives 0.887 mas RMS with an orbit against 0.718 for the single-source model. A flexible cubic motion model gives median year-by-year RMS 0.425 mas, closer to the orbit's 0.296 mas than the single-source comparison suggests. [All splits](../analysis/carbonsplits.csv) include these negative results. The Gaia fits and the refits share the same underlying measurements.

The period search and related stress tests use transit-averaged along-scan positions, a 0.08 mas error floor, a circular scan and several eccentric starting points. Two-day omission ranges are stability checks, not confidence intervals. We did not reproduce Gaia's full calibration or inter-observation covariance. The sources share 68 near-simultaneous scans. After subtracting each orbit, the residual correlation is about 0.17.

## Does the pair belong together?

The [El-Badry catalogue](../analysis/q/carbon1el) and [Shariat catalogue](https://zenodo.org/records/17957444) both list the pair. Their chance-alignment statistics are about 0.0138 and 0.00869 respectively. These catalogues overlap in underlying observations and their statistics should not be multiplied. Separation is 11.775 arcsec, about 7,347 AU using the DR4 mean orbital parallax. The older DR3 pair table gives 6,713 AU. The parallaxes agree within 0.75 combined standard errors. Their motion across the sky differs by 0.34 km/s with a two-axis uncertainty scale near 0.19 km/s. An illustrative two-solar-mass system at this projected separation has escape speed about 0.70 km/s. True separation and full relative speed can be larger.

The [three individual DESI velocities](../analysis/ex/rvep_C1B.csv) for B are +8.95, +9.39 and +9.73 km/s over six days in May 2021, each with a pipeline success flag and no RVS warning. The combined value is +10.13 ± 0.40 km/s. These are formal pipeline errors. The three observations cover far too little of a 1,703-day orbit to derive a systemic velocity. With the published orbit and a dark-companion approximation, the two possible sky-orbit orientations give rough systemic values of +8.8 and +11.5 km/s. A's noisy Gaia aggregate of +6.8 ± 13.7 km/s cannot test common motion at sub-km/s precision. The calcium-line search in A and B's Gaia spectra also falls short of a secure velocity determination.

The [NSS masses](../analysis/q/carbon_sm.csv) give a model-based mass near 0.55 solar masses for A's inner companion under negligible companion light. A white dwarf that transferred carbon is plausible. Neither its type nor B's inner companion has been directly identified. The [companion light test](carbon-mass.md) assesses how easily ordinary stars can reproduce the orbit.

## Is this already known?

**Yes, as a candidate quadruple.** Both identifiers occur together in **sequence 591** of [Islam (2026), version 2](https://arxiv.org/abs/2612.21015), revised December 24. The [Zenodo data release](https://doi.org/10.5281/zenodo.25563402) contains the [matching row](../analysis/prior/islam591.csv) in `catalogue/catalogue.csv`. The two periods, 1,272.81 and 1,703.22 days, come from the same Gaia solutions we used. The article is a preprint. This match settles priority for listing the candidate without independently confirming either orbit.

**The carbon connection is unusual in these two tables.** Comparing all 925 pairs (1,850 component entries with 1,849 distinct identifiers) to all 43,574 entries of Roulston et al. table 2 produced exactly **one** common identifier. It is the FAST score-5 component A. Searching by sky position independently gave the same single coincidence within 2 or 5 arcseconds, at 0.18 arcsec. A second hit within 15 arcseconds is B next to the same entry for A. See the [complete comparison summary](../data/results/carboncross.txt). The catalogues have different magnitude, sky, orbital and classification selection effects. This calculation cannot measure incidence or establish the first known case in the literature.

A June 2026 [Multiple Star Catalog](https://www.ctio.noirlab.edu/~atokovin/stars/newmsc-20260619.tar.gz) search had no entry within 23 arcminutes. Neither ID occurs in the 3,101-row [Ba/CH analysis data](https://arxiv.org/abs/2612.11312) checked here. An initial SIMBAD attempt failed. The later [Harvard mirror query](../analysis/prior/combined.csv) returned other fields successfully but no object within 18 arcseconds of B. Reliance on those checks alone would have missed row 591.

The useful follow-up would be to establish whether A's close companion is a white dwarf and to compare A's composition with its neighbour. If they formed together, B can provide a reference for the composition before any carbon was transferred. A spectral classification does not establish a transfer history.

### Reproduce the catalogue comparison

From the analysis directory download the [version 2 ZIP](https://zenodo.org/api/records/25563402/files/zenodo_v2.zip/content) and the [Roulston table](https://content.cld.iop.org/journals/0004-637X/982/2/184/revision1/apjadba53t2_mrt.txt). Run `python3 carboncross.py zenodo_v2.zip apjadba53t2_mrt.txt`. The script reads only the CSV from the ZIP and preserves the 64-bit identifiers as text. It prints checksums of the two tables. Coordinate matching uses the published coordinates as supplied, without correction for the epoch difference.

## Selection

We screened 2,219 candidates in Roulston table 2 with dereddened absolute G above 4 and DR3 parallax above both 0.35 mas and four quoted errors. This is a broader selection than the first carbon search. Matching Gaia GBMS and the 5 kpc catalogue with R below 0.1 gave 37 records for 34 distinct carbon candidates. Two have FAST score 5. This pair stood out because each wide component also has a DR4 orbital solution. The other confirmed carbon case, Gaia 638720258924666368, did not show the same double-orbit evidence. This was an exploratory search.

A second possible 2+2, Gaia 5540535956775983488 and 5540536472172023040, has a weaker 196-day solution, a much wider separation near 38,100 AU and no FAST classification. The catalogue velocity difference is large for that separation. A mechanism involving short-orbit velocities is possible but unresolved. Keep that pair behind the first one.
