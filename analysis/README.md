# Reproduction guide

Run these commands from this directory. The supplied small files are a snapshot. All-sky raw partitions and large TESS image cubes stay with the upstream archives. The tables in ../data/results preserve the published checkpoint even when the working files here are regenerated.

## Offline

Install the dependencies in requirements.txt in a separate Python environment. These commands overwrite their matching derived tables in the current folder. Run them in a clean checkout.

```sh
python3 derive_redorbit.py
python3 spectest.py
python3 reorbit.py
python3 refitq.py
python3 rvorbit.py
python3 evaltiming.py
```

* `original/` contains the first red star's astrometric inputs and sensitivity tests. Run `python3 validation.py`, `python3 sensitivity.py` and `python3 leverage.py` inside that directory.
* `tri/epoch` and `tri/epochC` are Gaia along-scan transit data for the carbon candidate and wide neighbor. The orbital refits are independent calculations on the same Gaia observations. Added error floors are modeling choices.
* `q/` holds analogous transit data for other candidates. The rows for apparent single sources in refits.csv are controls. A spurious eccentric solution can fit training noise and predict worse than a five-parameter model.
* `rv/` contains Gaia RVS observations and derived velocity tests. `db_86.csv` holds the same double-lined transits as Gaia's RVS epoch double table.
* `etv.csv` and `alternative.csv` are event-level timing tables. `evaltiming.py` works offline from those. Regenerating individual eclipse times from image pixels requires TESS files.
* `targets.csv` maps local row numbers and components 1, 2 to full Gaia identifiers. Treat the identifiers as strings or exact 64-bit integers. Spreadsheet floating-point import corrupts the final digits.
* `fullmodels.csv` contains selected Gaia DR4 variability rows. `q.csv` contains selected NSS two-body orbit fields. `../data/provenance.csv` records public request URLs and checksums for directly retrieved inputs with local request records.

Quoted RMS values are descriptive. A held-out season is one group of adjacent sectors. Both primary and secondary minima use the same light curve and cannot be counted as independent experiments.

## ES 1056 spectroscopy

Run `python3 doubletest.py` followed by `python3 outertest.py` and `python3 esfig.py`. The figure is written to analysis/figures. The small observational data are included. See the velocity report for the distinction between the 12 training spectra and 19 test spectra.

## Carbon candidates

* `python3 carbontest.py` refits Gaia epoch series for three carbon pairs, then tests held-out intervals and shared-scan residuals. The most useful table is carbonsplits.csv. The two controls labelled 86 and 96 are from the eclipse search.
* `python3 cphysics.py` computes projected velocities, distances, photocentre mass functions, estimated velocity excursions and the calcium-line diagnostics.
* `python3 mwsread.py` checks the three small DESI Milky Way Survey FITS tables against the archive SHA256 files and extracts the rows for the neighbour. `python3 cfig.py` draws the summary from the two Gaia series, calibrated XP flux and extracted DESI spectrum.
* `python3 xptest.py` runs the DR3 comparison from the saved flux arrays. `python3 xpcolor.py` repeats it within colour windows and calibrates the newer DR4 XP files. The targets in the near-neighbour search are preselected carbon candidates. The comparison is not representative of the general sky.
* `../data/carbon-sources.csv` lists upstream URLs for the larger files. The DESI raw files total about 1.05 GB. If downloaded into the ex directory with their listed filenames, `python3 desiread.py` re-extracts the two targets. With the DR3 coefficient batches in xp/ and tri/target.csv restored from the same manifest, `python3 xptest.py --recalibrate` regenerates the comparison spectra. Local copies of the archive inputs are preferable to repeatedly downloading them.
* Source codes C0 or carbon0 refer to the first carbon candidate (5746989086150710656). C1 is the FAST-confirmed 1406625501955834368 pair. C2 is the 5540535956775983488 pair. C3 is a control with primary 638720258924666368. The signatures of curves fitted to C3 are not interpreted as detections.

## Timing from TESS

`tc/` contains compressed time series, masks, aperture sums, predictor columns, variability images and centroid fits. The primary and alternate timing checks can run offline directly from these arrays. Use the command sequence in [the timing report](../reports/eclipse-timing.md). To repeat the pixel extraction, download the TESS ZIP files listed in ../data/tess-sources.csv under their listed names into T/. The source files are unmodified MAST responses. Run the pixel pipeline in a separate checkout if preserving the compact arrays. The SHA256 values describe the retrieved files. ZIP metadata from a later request can differ.

Use `python3 rebuild_pixels.py 86 96` to rebuild only the two highest-priority timing cases, or omit the numbers to reduce all available ZIPs. This overwrites matching tc/ files with larger pixel caches and writes compact replacements into out-tc/. The new summary goes into rebuilt-sectors.csv. The submitted tresults.csv also records additional exploratory targets with no associated compact cache.

## Resolved binaries

Run `python3 periods.py` for the [ZTF frequency search and fixed-template predictions](periods.csv). The d_own and d_other columns give the distance in inverse observing spans from the strongest frequency to the orbital frequency or twice that frequency. The harmonic column is a rounded ratio and has no independent significance. In each series own_rank is the rank of the first matching peak among the top ten, with 0 for no match. The diff_low and diff_high columns bracket the middle 95% of night-wise bootstrap differences in correlation.

Run `python3 aliases.py` for the [alternative-period tests](aliases.csv). Each seed can move by ±0.45 divided by the early observing span in days. Fit a separate 12-harmonic regression to each earlier ZTF series with at least 110 early and 32 later visits. The later visits are reserved for evaluation. This flexible regression can favor the half period when the eclipse shapes are similar or narrow. Run `python3 oddcheck.py` to test that ambiguity directly in TESS pixels, `python3 releasecheck.py` for the [identifier changes](names.csv) and sensitivity to the Gaia release, and `python3 groundfig.py` for the comparison plot. The periods.csv sample includes weak examples. The earlier, broader ground.csv and tresults.csv also include targets whose full inputs are not bundled.

## VLT velocity extraction

The [VLT report](../reports/VLT-105.md) lists the commands and the upstream data. The five template numbers 0 through 4 correspond to Gaia-ESO targets 10193576+1952114, 14002617−1008468, 12120814−4102263, 09115244−6459462 and 14000945−2810587. The adopted catalogue velocities in km/s are 12.38, 20.91, 39.35, 1.66 and −26.05. These are empirical comparisons of similar cool spectra. They are not certified radial-velocity standards. GIRAFFE reductions of the same four exposures are treated as the same observations. File views10.csv contains two separate HR10 traces. File views21.csv is the corresponding HR21 measurement. In the combined-spectrum table the target index −1 denotes the actual target and a positive target denotes a comparison star.

Run `python3 pairrv.py` for direct use of Gaia's valid single-line visits. Neither 105 source has valid single-line measurements. For STI 2097 the model for A improves median absolute error while giving essentially unchanged cross-validated RMS. For B it changes cross-validated RMS from 99.9 to 85.1 km/s. The fitted systemic velocities of about +4 and +6 km/s have broad uncertainties. These data cannot verify binding.

## Final checks and supplemental observations

Run `python3 verify.py` from this directory to check the archive input hashes, local links, key IDs and selected numerical results. The [all-sky search](../survey/README.md) has its own replay instructions. The cross-checks using a clean copy of this repository are described in [verification](../reports/verification.md).

* [Relative astrometry, velocity controls and drift tests](../reports/orbit-checks.md)
* [SuperWASP time series](../reports/superwasp.md)
* [Comparison of the 925 astrometric pairs with the Roulston table](../reports/carbon-pair.md)
* [Mass and luminosity grids, UV coverage](../reports/carbon-mass.md)
* [Roman WFI14 observations and both extracted spectra](../reports/roman.md)
