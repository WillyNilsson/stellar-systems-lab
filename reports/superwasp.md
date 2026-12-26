# Older observations of two double stars

**SuperWASP recorded the light variations of both binaries in ES 1056 years before TESS observed them.** The measurements are too scattered to check the proposed fifth star through eclipse timing. A second field, TIC 89062612 and its neighbour, shows both periods much more weakly. Both SuperWASP apertures blend the stars. Their individual locations come from other measurements.

![Changes in brightness grouped by the four periods](../figures/wasp.png)

## Measurements from the NASA Exoplanet Archive

* [1SWASP J014553.14+511030.3](https://exoplanetarchive.ipac.caltech.edu/data/ETSS/SuperWASP/TBL/DR1/tile024138/1SWASP_J014553.14+511030.3_lc.tbl) has 7,230 measurements in 2004–2008. Most are from 2007. This is the [ES 1056](ES-1056.md) field.
* [1SWASP J033818.51−272230.4](https://exoplanetarchive.ipac.caltech.edu/data/ETSS/SuperWASP/TBL/DR1/tile054060/1SWASP_J033818.51-272230.4_lc.tbl) has 8,796 measurements in 2006–2008. This is the [TIC 89062612 field](VLT-105.md).
* Searches in the same archive around [TIC 45523745](../analysis/ex/was96), [the carbon pair](../analysis/ex/wasc1) and [the original red star](../analysis/ex/wasred) returned valid column headers and zero rows. Those are searches of the SuperWASP DR1 time series index within ±0.007° in right ascension and ±0.005° in declination. They carry no weight against binarity.

## Could the same eclipses be seen so long ago?

Use the Gaia DR4 periods, phases and shapes without fitting a new period. Remove a separate mean from each camera-night and from the two model columns. Measure the correlation of each source after projecting out the other. We group observations taken on the same night together, including simultaneous cameras. In one test we give every night an independent phase shift for the tested source. In the other we flip the signs of each night's contribution to the correlation. Both searches were targeted. Neither statistic estimates the probability of binding.

| Field and processing | Kept points | Nights | Partial correlations A, B | Random phases at least as strong, A, B out of 1,999 | Sign flips at least as strong, A, B out of 10,000 |
|---|---:|---:|---:|---:|---:|
| ES 1056, corrected | 6,428 | 88 | .554, .208 | 0, 0 | 0, 1 |
| ES 1056, original | 7,154 | 90 | .448, .184 | 0, 0 | 0, 2 |
| TIC field, corrected | 7,710 | 145 | .081, .072 | 0, 0 | 0, 0 |
| TIC field, original | 8,235 | 147 | .057, .060 | 5, 31 | 212, 392 |

The ES 1056 results reproduce both periods in both reductions, which use the same photons. For TIC 89062612 the effect is small. Neither period improves predictions in every camera-year of the uncorrected series. The [ZTF and TESS analysis](resolved-pairs.md) gives much stronger evidence for two spatially distinct signals there.

We used the [archive flux columns](https://exoplanetarchive.ipac.caltech.edu/docs/SuperWASPProcessing.html) TAMFLUX2 and FLUX2 separately. Corrected and original runs can keep different visits. HJD UTC was converted approximately to barycentric TCB. Flux limits were 20–95 and 0.1–4 micro-Vegas and upper error limits 2 and 0.3 for the ES and TIC fields, respectively. All selected camera-years have at least 100 points. Observations are divided by the camera-year median and clipped to 0.73–1.27 before subtraction of camera-night means in the statistical tests. The plot uses a separate robust fit to the original normalized series with camera-year offsets so that the eclipse profiles remain visible.

## Timing is less reliable

For ES 1056 we used six harmonics for the neighbouring rapid variation and allowed the 6.63-day eclipse profile to shift by up to one hour. In corrected 2007 data the primary eclipse offsets relative to the adopted Gaia ephemeris are about −1,579 s for camera 143 and +360 s for 145. The secondary offsets are +2,225 s and +800 s. The test only removes the other eclipse's centre, keeping observations within 2.57 days of the one being measured. The physical delay signal expected for the proposed long orbit is only a few hundred seconds. Neither the camera agreement nor an extrapolated period is adequate for testing that delay here. [The velocity and relative-position checks](orbit-checks.md) are more informative.

## Reproduce

From the analysis directory run `python3 swcheck.py`, `python3 swphase.py` and `python3 swfig.py`. The [camera split and timing offsets](../data/results/wasp.txt), [phase counts](../analysis/wasp-phase.csv) and [individual leave-night-out errors](../analysis/wasp-test.csv) retain the weak results. The errors test fitted amplitudes after within-night centering. They do not predict the absolute brightness of a new night.

This analysis uses the first public WASP release provided by the WASP consortium and distributed through the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/docs/SuperWASPMission.html). See [Butters et al. (2010)](https://ui.adsabs.harvard.edu/abs/2010A%26A...520L..10B/abstract).
