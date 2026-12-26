# Testing Gaia orbits with eclipse times in TIC 45523745 and ES 1056
Willy Nilsson

## Abstract
An outer orbit can shift the arrival times of primary and secondary eclipses together. We test this prediction with TESS observations of two systems selected from Gaia DR4. For TIC 45523745 the positive orientation of a 903.6-day orbit reduces the root mean square error of held-out season predictions from 351 to 57 seconds. The improvement persists across alternative reductions. ES 1056 B presents a different result. Its 1,121-day astrometric signal survives subtraction of the visual neighbour, yet eclipse timing is sensitive to aperture choice and the predicted velocity amplitude overestimates the shift in some samples. The first target provides a timing check on a previously proposed triple. A fifth star in ES 1056 remains a candidate.

## 1   Two clocks per system
The position of a source blended with a companion follows the centre of light. The arrival time of an eclipse follows the line-of-sight position of the eclipsing pair. A third body can move both primary and secondary eclipse times in the same direction. Changes in eclipse shape or apsidal orientation can shift the two measured times differently. This motivates a common light-time prediction with separate ephemeris corrections.

| Eclipsing target | Gaia source identifier | Inner period | Sky orbit |
| --- | --- | --- | --- |
| TIC 45523745 | 5316825163457537024 | 2.399003 d | 903.6 ± 3.9 d |
| ES 1056 B | 406105650514254080 | 6.634725 d | 1,121.1 ± 6.1 d |

Table 1. Gaia identifiers and periods [1, 2]. The second target is TIC 299431699. Both fields have a nearby variable source inside a TESS pixel.

We selected both targets after seeing Gaia orbit solutions. The Gaia mass catalogue already treats the inner pair of TIC 45523745 as multiple. Our question is whether the published orbit predicts the eclipse times recorded by TESS. This retrospective test cannot measure the population frequency of hierarchical systems.

As a check within Gaia, the first 59 astrometric visits to TIC 45523745 give a period of 901.6 days. On the final 20 visits, the root mean square error falls from 0.405 to 0.041 mas when the orbit is included. The TESS test uses separate observations.
---
## 2   A test across observing seasons
We used [TESScut](https://mast.stsci.edu/tesscut/) image series from MAST [3, 4]. To limit leakage from the other star, we fit its modulation outside the target eclipses. We fitted a generalized Gaussian eclipse profile with a sloping baseline, averaging over ten points per exposure. We required a depth above four residual standard deviations, a formal timing error below 240 seconds and a width between 0.46 and 1.68 times the starting scale.

The main aperture extends 1.6 pixels from the pair midpoint. Alternative reductions weight pixels with a Gaussian centred on the target, with standard deviations of 0.85 pixel (PSF) and 0.52 pixel (tight). The point spread function (PSF) label describes a weighting function. We did not fit a calibrated detector response. Primary and secondary time residuals are relative to the Gaia ephemeris. The conversion from TESS times to Gaia barycentric coordinate time (TCB) uses an approximate target-specific barycentric correction. The neglected spacecraft displacement can contribute an error of order one second.

We compute the delay in seconds from the published photocentre orbit. Write A = 499.0048 (a₀ / ϖ) sin i, where axis a₀ and parallax ϖ are in the same units. With argument of periastron ω, eccentricity e and eccentric anomaly E at the observation, the prediction is

Δt = A [sin ω (cos E − e) + cos ω √(1 − e²) sin E].

We compare zero delay with both signs of Δt because astrometry alone leaves the node ambiguous. The photocentre amplitude may differ from the barycentric amplitude. We therefore also fit one common multiplier where the data support it. The models assume Keplerian light time and omit dynamical perturbations of the inner orbit.

Each sector contributes one median time residual and one mean predicted delay per eclipse type, equally weighted. For each sign we subtract the fixed delay, fit an intercept and slope per eclipse type on the training seasons, then restore the delay for prediction. We pool squared errors over withheld sector summaries. Orientation and the cases themselves were inspected earlier. Reporting both signs keeps this choice visible.

| TESS target | Sectors by season | Primary / secondary times |
| --- | --- | --- |
| TIC 45523745 | 8-10, 35-36, 62-63, 89-90 | 92 / 85 |
| ES 1056 B | 18, 58, 85 | 9 / 11 |

Table 2. Aperture photometry. For the first source, sector 37 was excluded at a detector edge. Only one primary minimum contributes to sector 85 of ES 1056 B. Primary and secondary measurements share instrumental systematics.
---
## 3   Where the prediction survives
<!-- chart:clocks -->
| Star | Reduction | Zero (s) | Positive (s) |
| --- | --- | --- | --- |
| TIC 45523745 | Aperture | 351.1 | 56.8 |
| TIC 45523745 | PSF | 337.1 | 47.9 |
| TIC 45523745 | Tight | 344.1 | 52.5 |
| ES 1056 B | Aperture | 414.4 | 228.0 |
| ES 1056 B | PSF | 417.5 | 286.9 |
| ES 1056 B | Tight | 373.2 | 379.8 |
<!-- /chart -->

Figure 1. Leave-one-season-out root mean square error in seconds. Each line connects the zero-delay fit and the positive Gaia prediction. The tight aperture reverses the direction of the effect for ES 1056 B.

For TIC 45523745 the aperture analysis gives 351.1, 56.8 and 648.1 seconds with zero, positive and negative delays. All four seasons improve with the positive sign. Fitting the amplitude gives 1.19 times the photocentre prediction, ranging from 1.18 to 1.28 when one season is omitted. A fourth, reflection-based measurement gives 365, 80 and 660 seconds for the three fixed models. Alternative extractions reuse the same images.

A smooth timing trend could also extrapolate over a short baseline. In a separate calculation by eclipse type, a quadratic model gave held-out errors of 117 and 67 seconds, compared with 56 and 58 seconds for the preferred Gaia orientation. The smaller margin for secondary eclipses and four-season coverage limit the precision of the physical interpretation. In a separate scan at fixed delay amplitude, 6.05% of primary and 5.50% of secondary trial phases fit at least as well as the catalogue phase. This comparison varies a single orbit's phase and supplies no false discovery rate.

For ES 1056 B the aperture fit gives 414, 228 and 946 seconds. The two early sectors sample nearly equal predicted delays of about −285 seconds. Sector 85 is near +211 seconds. Two training seasons give four summaries and four linear coefficients. They do not determine an additional free amplitude. A reflection-based extraction lacks one sector summary and worsens with the positive delay under a shared-slope fit.

Extrapolating the ES 1056 B aperture model to two SuperWASP cameras in 2007 [5] changes RMS from 1,439 to 956 seconds on corrected flux. It worsens from 1,260 to 1,354 seconds on original flux. The exercise uses mean camera times and delays. Camera-dependent eclipse shapes and the long extrapolation prevent a historical confirmation.
---
## 4   Testing ES 1056 with positions and velocities
ES 1056 is the historical visual double WDS 01458+5110 [7]. Its components lie 4.775 arcsec apart. A, Gaia 406105650512072064, has 32 velocities tracing a 0.710780-day signal. Twelve double-lined observations of B identify the 6.635-day pair. Fitting a short-period velocity curve predicts the omitted line separations with RMS 4.82 km/s, versus 23.52 km/s for a training-set median. These data establish two short-period systems. The fifth-star question depends on a much longer motion in B.

We differenced 81 nearly simultaneous along-scan positions of B and A. In 36 time groups, the cross-validated scatter falls from 0.457 to 0.100 mas when the 1,121-day orbit is added to position, proper motion, differential parallax and third and fifth angle harmonics. The nonlinear elements are fixed from the full solution, so this check reuses information in the held-out scans. A local fit freeing period, eccentricity and phase gives 1,121.7 days. Fitting the short period and its first harmonic alone leaves 0.501 mas. An error specific to B could survive the subtraction.

We also differentiated the predicted delay and compared it with the common velocity of both sets of lines. Each regression includes an intercept, signed half-separation, sine and cosine of twice the scan angle and a deblending indicator. We withhold groups separated by gaps above two days. Of 31 measured line centres, 27 have a scan angle within 0.01 day. The two samples overlap and the short-period line profiles stay fixed.

| Scan-matched sample | Zero | Full | Fitted | Scale |
| --- | --- | --- | --- | --- |
| 27 visits, 20 groups | 2.95 | 3.11 | 2.29 | 0.46 |
| 18 outside profile training, 12 groups | 3.76 | 3.24 | 3.45 | 0.57 |

Table 3. Held-out RMS in km/s. The scale is the multiplier estimated on the whole indicated sample. The fitted column refits it on the training set for each fold.

Individual line scales in the smaller sample range from −0.92 to +1.27. Gaia flags also record a rejected combined solution. Agreement at a reduced amplitude could reflect photocentre light, profile errors or window overlap. Independent spectra across the outer orbit are needed to distinguish these possibilities.
---
## 5   Interpretation and reproducibility
The clearest result is the successful timing prediction for TIC 45523745. It pertains to the inner triple. Gaia velocities of −5.20 ± 2.34 km/s for this source and +101.45 ± 15.82 km/s for its neighbour TIC 45523742 would preclude binding if both represented systemic motion. The latter is flagged with an outlier probability of 0.74. A search of its epoch spectra produced a velocity signal matched or exceeded by 34 of 249 randomized phase trials. Their physical association remains open.

ES 1056 B has strong evidence for additional sky motion, with weaker timing and velocity corroboration. A bound triple next to a binary remains plausible. Neither a measurement of the outermost orbit nor a confirmed fifth stellar component follows from these tests.

The [archived analysis](https://doi.org/10.5281/zenodo.25645229) [6] contains TESS product identifiers, extracted times, Gaia observations and the failed comparisons. From the repository root, verify_clocks.py recalculates the light-time curve, the sector medians and the principal timing and velocity holdouts. It starts from measured eclipse times and line centres. The larger analysis scripts etv.py, relative86.py, outertest.py and eschecks.py document extraction, relative astrometry and sensitivity to scan geometry.

Willy Nilsson directed the investigation. OpenAI Codex assisted with archive retrieval, software, analysis and drafting. We acknowledge ESA Gaia and DPAC, NASA TESS and the Mikulski Archive for Space Telescopes at STScI, the Washington Double Star Catalog, and the WASP consortium and NASA Exoplanet Archive for SuperWASP DR1. No archive endorses the interpretations.

## References

[1] ESA and Gaia DPAC. Gaia DR4 documentation, nss_two_body_orbit. [Documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_two_body_orbit.html).

[2] ESA and Gaia DPAC. Gaia DR4 documentation, eclipsing binaries. [Documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_eb/ssec_cu7var_eb_intro.html).

[3] Ricker, G. R. et al. (2014). Transiting Exoplanet Survey Satellite. JATIS 1, 014003. [doi:10.1117/1.JATIS.1.1.014003](https://doi.org/10.1117/1.JATIS.1.1.014003).

[4] STScI. TESS data products at the Mikulski Archive for Space Telescopes. [Documentation](https://archive.stsci.edu/missions-and-data/tess).

[5] Butters, O. W. et al. (2010). The first WASP public data release. A&A 520, L10. [doi:10.1051/0004-6361/201015655](https://doi.org/10.1051/0004-6361/201015655).

[6] Nilsson, W. (2026). Stellar systems lab: archival tests of candidate hierarchical stars. Zenodo, version 1.1.0. [doi:10.5281/zenodo.25645229](https://doi.org/10.5281/zenodo.25645229).

[7] US Naval Observatory. The Washington Double Star Catalog, VizieR B/wds. [Documentation](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=B/wds).
