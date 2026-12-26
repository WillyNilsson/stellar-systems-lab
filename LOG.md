# Findings and corrections

## 2026-12-25 UTC · First cross-checks

### Correction to the proposed carbon-dwarf triple

The faint star 12.36 arcseconds from Gaia 5746989086150710656 already appears with it in Gaia DR4 GBMS group 3118951. Their published R ratio is 0.0014725663. The other distant member of the catalogue group has a very different parallax and R near 0.98. The catalogue grouping alone does not count the stars in the close orbit. Withdraw the suggestion that the wide pair is new.

A fit to 50 of the 67 usable Gaia visits predicts the last 17 at about 0.14 mas RMS. A five-parameter fit gives 1.56 mas RMS on the same visits. The orbit is about 485 days. The carbon classification and the identity of the inner companion still require separate evidence.

### ES 1056

The 0.71078-day component is a spectroscopic binary with strong orbital brightness variation. A grazing eclipse and ellipsoidal variation need care. The 6.63472-day component shows two velocity tracks. Fitting the absolute separation of the two lines and leaving one epoch out gives 4.82 km/s RMS across 12 visits. A constant separation estimated by the training median gives 23.52 km/s RMS. The second component also has an approximately 1,121-day astrometric orbit. Its center velocity is consistent with the direction of the predicted long orbit, subject to the small sample and spectral blending.

### TIC 45523745 and TIC 45523742

The brighter binary has a 2.399-day orbit within a 904-day astrometric orbit. The published Gaia mass table already uses a multiple-star interpretation. The predicted light-travel delay reduces the scatter of the nine TESS sector median primary eclipse times from 136 s to 24 s after fitting an epoch and a constant period. The corresponding change for secondary eclipses is 139 s to 30 s. There are four independent observing seasons at most. A quadratic timing model is competitive in some tests.

The other binary cycles every 0.243 days. Gaia lists +101.45 ± 15.82 km/s for this faint neighbor and −5.20 ± 2.34 km/s for the brighter source. A stationary difference this large would rule out binding. The faint estimate has outlier probability 0.74, all 38 individual velocity fields are missing, and several spectral shifts fit. Keep the wide association provisional.

### Original red star

There are 32 Gaia RVS epoch spectra, each extremely noisy. A calcium-triplet scan allowing both astrometric signs did not recover a reliable velocity. Randomizing the signs of the epoch contributions gave an equal or larger maximum in 2,401 of 4,096 trials. The other carbon candidate gives a peak near its catalogued 76 km/s in the same procedure. These spectra cover only 846–870 nm and cannot establish a dwarf S classification.

### Search in progress

The input Gaia DR4 eclipsing-binary table has 2,392,500 distinct source IDs. Coverage, selection, prior-art checks, follow-up, and rejected alternatives are being recorded as the analysis proceeds. This is a targeted validation exercise, with no estimate of the Galactic frequency of these systems.

## 2026-12-26 UTC · Spectral check on the possible five-star system

The 6.635-day orbit predicts the other 19 spectra of ES 1056 B. When we use the common shift of the two sets of lines to test the long orbit, the 19-visit set favors 0.94 of the predicted scale, while the full set favors 0.67. Gaia's attempted combined fit failed. See the [complete test and limitations](reports/ES-1056.md). The visual pair and several component measurements already existed.

## 2026-12-26 UTC · A stronger carbon lead

The [new carbon pair](reports/carbon-pair.md) combines a published FAST identification, a clean DESI stellar spectrum of the known wide neighbour and two Gaia orbit fits. The primary's period is stable. The neighbour's is sensitive to the time span, and the alleged DESI galaxy classification comes from a record with no accepted exposures. Both adverse results are retained. The [first carbon candidate](reports/carbon-triple.md) lacks FAST confirmation. Of 44 labelled comparisons at similar colour, 42 were already carbon stars before we matched the spectral features.

## 2026-12-26 UTC · TESS timing and an adverse velocity

The [TIC 45523745 timing analysis](reports/eclipse-timing.md) now includes two timing methods, an orbital phase sweep and whole-season prediction tests. The observed data favor the Gaia delay over a constant period. The weaker secondary timing comparison can tie a quadratic trend. The neighbouring binary's velocity remains unresolved. TESS sector 37 fell entirely on collateral detector columns and is excluded.

## 2026-12-26 UTC · Two clocks at separate positions

The [ground and TESS checks](reports/resolved-pairs.md) identify two independent brightness periods in multiple fields. The TIC 89062612 pair has consistent sky motion across two Gaia releases, but the radial velocities need work. STI 2097 has strong alternating minima on both sources and weaker agreement between astrometric releases. The older DR3 period of 0.34979 days for a third candidate fails prediction. ATLAS had already found a value near 0.62 days. A changed Gaia ID concealed a known wide companion in row 212. A successful asynchronous SIMBAD query recovered citations for known multiples, including CzeV 2708.

## 2026-12-26 UTC · All-sky search completed

The [all-sky search](survey/README.md) accounts for 2,392,500 distinct eclipse-candidate IDs. The main-data cut retains 939,931. We found 96 tight pairs with distinct periods and eight corresponding matches across 32 displaced, ordered comparison catalogues. All 4,480 unmatched IDs were recovered in a separate table flagged outside the main catalogue. Adding them yielded no extra tight pairs. Fifty-nine of the 96 match the 5 kpc catalogue by position. SkyDex already discusses the attractive 3.536 / 2.197 day candidate found near the end. An offline rerun reproduced all observed and displaced-pair tables.

## 2026-12-26 UTC · Individual exposures explain a velocity discrepancy

[Four original VLT frames](reports/VLT-105.md) show opposing velocity changes in TIC 89062612. A fit tied to its period predicts line separations with 14 km/s RMS, compared with 50 for a constant and 98 for the neighbouring star's period. The first separation matches the published single-observation value much better than a combined spectrum does. The individual component velocities differ from the paper and the HR21 combined-spectrum preference is weak. Only one night is available. The neighbouring star's apparent velocity curve in Gaia spectra is ambiguous. For STI 2097 the [direct velocity test](analysis/pairrv.csv) supports orbital motion more clearly for B than for A.

## 2026-12-26 UTC · A prior quadruple entry and a rare catalogue overlap

The [carbon pair](reports/carbon-pair.md) is already row 591 in [Islam's 925-pair catalogue](https://doi.org/10.5281/zenodo.25563402). This corrects the earlier inconclusive priority search. Both periods agree because the Gaia fits are shared. [Checking all 43,574 carbon candidates](data/results/carboncross.txt) gave exactly one ID in common, the confirmed carbon star in this pair. That fact is specific to these catalogues. The possible white dwarf and any past mass transfer remain inferences.

## 2026-12-26 UTC · A relative sky-position check and a weaker velocity test

Using [81 nearly simultaneous measurements](reports/orbit-checks.md), subtracting ES 1056 A from B retained a 1,122-day solution. It predicts withheld relative positions to 0.100 mas against 0.457 with drift and angle controls. The 6.635-day motion alone is far too small. Allowing for scan direction weakens the long-period velocity prediction and reverses the RMS improvement in the full angle-matched set. We retain the fifth body as a candidate. The same drift checks find strong curvature in both carbon components, with a less stable period in B.

## 2026-12-26 UTC · Last three fields in the extended sample

[Further TESS tests](reports/resolved-pairs.md) localized two signals for the known SkyDex case and show strong alternating eclipse depths for both sources in row 221. The faint first component in row 222 is a less reliable case. Row 220 has only 11 valid velocities on one component. The swapped and correct periods give similar errors. Repeated SIMBAD service failures on these fields do not count as negative results.

## 2026-12-26 UTC · Two older SuperWASP light curves

[SuperWASP](reports/superwasp.md) gives 7,230 measurements of ES 1056 and 8,796 around TIC 89062612. Both periods occur in each blended field. For ES 1056 the result survives use of original fluxes and randomized observing nights. Camera-to-camera timing differences exceed the predicted delay from the proposed fifth star. Both TIC signals are weak in the original fluxes. The other three field searches returned valid empty tables.

## 2026-12-26 UTC · Dark companion model and archive coverage

The [carbon dwarf mass test](reports/carbon-mass.md) gives 0.58 solar masses for a dark companion at the assumed primary mass. A single ordinary star on the adopted sequence falls short of the observed photocentre motion. A more complex multiple or changed luminosity assumptions could mimic it. The GALEX catalogue gap does not rule out a hot companion. MAST also returned a Roman commissioning record for this field, checked separately on the detector.

## 2026-12-26 UTC · Two infrared spectra in Roman commissioning data

We recovered [separate traces](reports/roman.md) in the 149 s WFI14 prism exposure on November 12. Their central columns differ by 0.21 and 0.24 pixel from predictions using other field sources. Four field controls were serious mismatches. Some central pixels in every spectral row carry jump flags. The signal survives a check on the unflagged wings. We retain the count profiles with an approximate wavelength scale and make no abundance or white-dwarf claim from them.

## 26 December 2026 · public baseline and follow-up plan

[GitHub v1.0.0](https://github.com/WillyNilsson/stellar-systems-lab/releases/tag/v1.0.0) is commit 26e8be6f82afce7ecb59aae54cc3b8ac3d79dd3b. The published [Zenodo copy](https://doi.org/10.5281/zenodo.25644941) matched the service's reported length and checksum. All 693 files inside matched a local git archive of the commit by SHA-256 after removing the enclosing folder. The [follow-up tests](reports/test-plan.md) start from this baseline.

## 26 December 2026 · model comparison and injection tests

[Four long-period signals and two controls](reports/challenges.md). The carbon neighbour fails the shortened-series test and passes the full one. Companion-light counterexamples, wide-orbit velocity limits and an independent Roman edge transfer constrain the interpretation.

## 26 December 2026 · cross-checks, failures and earlier catalogues

The [timing and velocity tests](reports/secondary-tests.md) favour a light-time effect for TIC 45523745. ES 1056 is more sensitive to scan geometry and aperture. The proposed velocity for TIC 89062610 fails to beat a stationary template on withheld groups. A fresh red-star fit is sensitive to 2015. The [survey follow-up](survey/follow-up.md) identifies 81 of 96 pairs in two earlier catalogues and reports six detailed history checks. All three top-level offline replays ran locally. They test selected numerical statements.

## 26 December 2026 · tested release

The [v1.1.0 release](https://github.com/WillyNilsson/stellar-systems-lab/releases/tag/v1.1.0) points to 1dba7b00b5469c816f1ecdde295527c99fa77b57. The [Zenodo copy](https://doi.org/10.5281/zenodo.25645229) passed its size and checksum tests and all 753 member files matched a clean git archive by SHA-256. The three top-level scripts ran from the clean export using Python with isolated mode, site packages disabled and bytecode generation off.
