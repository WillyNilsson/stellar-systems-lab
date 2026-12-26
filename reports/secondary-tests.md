# Testing velocity, timing and mass interpretations

## ES 1056 and TIC 45523745

We used [the 31 line centres](../analysis/rv/centres86.csv) measured previously. For 27 we could match a Gaia scan angle within 0.01 day. A nearby star can affect a dispersed spectrum more strongly at some orientations. We considered two controls. The first uses sine and cosine at twice the scan angle and a deblending indicator. The second uses that indicator, a Gaussian of projected across-scan distance at a trial width and the same function multiplied by signed along-scan distance. This is a geometric proxy. We have no calibrated window overlap model. Every fit includes an intercept and half the signed separation of the two lines as a nuisance predictor. Withhold each group defined by a gap above two days. The velocity orientation was already known from earlier fits.

| Sample and nuisance terms | Fitted scale | Held-out RMS without / with full / with fitted amplitude, km/s |
|---|---:|---:|
| All 27, angle and deblending | 0.46 | 2.95 / 3.11 / 2.29 |
| 18 outside line-profile training, same terms | 0.57 | 3.76 / 3.24 / 3.45 |
| All 27, 1 arcsec width | 0.48 | 2.94 / 3.28 / 2.50 |
| 18 outside training, 1 arcsec width | 0.62 | 4.23 / 3.57 / 3.90 |

The fitted effect is often positive but sensitive to line choice. In the 18-visit sample with angle and deblending terms, the three separate line scales are +1.27, +0.45 and −0.92. Filtering to large projected cross-scan distances leaves just seven groups and unstable extrapolations. We retain those failures in the [full table](../analysis/challenges/scancontrol.csv). We do not regard the velocity data as independent confirmation of the proposed hierarchy.

**Two types of eclipse, one predicted delay.** We took the median time residual and mean predicted delay per eclipse type and TESS sector. Separate intercepts and slopes absorb linear period errors and an opposite linear shift in the two eclipse times. We add the same Gaia light-travel delay to both clocks with each of the two signs fixed in turn. We withhold a whole observing season, refit nuisance terms and pool predictions. Both stars are selected cases and the signs have been inspected before. All extractions share pixels.

| Target and reduction | No delay | Positive sign | Negative sign |
|---|---:|---:|---:|
| ES 1056 B, aperture | 414 s | 228 s | 946 s |
| ES 1056 B, PSF | 417 s | 287 s | 932 s |
| ES 1056 B, tight aperture | 373 s | 380 s | 859 s |
| TIC 45523745, aperture | 351 s | 57 s | 648 s |
| TIC 45523745, PSF | 337 s | 48 s | 634 s |
| TIC 45523745, tight aperture | 344 s | 52 s | 641 s |

The ES 1056 summaries contain three seasons and only **one** measured primary eclipse in sector 85 per principal reduction. A free scale is underdetermined in the four-summary training sets. We leave those validation fields empty. The reflection-based extraction lacks a summary and worsens with the positive delay even under the shared-slope baseline. Extrapolating the split-slope aperture model to two 2007 SuperWASP cameras changes RMS from 1,439 to 956 seconds on corrected flux but from 1,260 to 1,354 seconds on original flux. These approximations use average camera times and delays. Camera offsets, shapes, long extrapolation and time-system uncertainties rule out a convincing historical test.

TIC 45523745 fares better. All four aperture-model season holdouts improve. All four reductions including reflection favour a delay. The free aperture scale is 1.19, spanning 1.18–1.28 when omitting one season. This independently supports the timing of the inner triple's long orbit. The offset from unity deserves caution when inferring masses. See [measurements](../analysis/challenges/medians.csv), [tests](../analysis/challenges/clockcheck.csv), [historical predictions](../analysis/challenges/historic.csv) and [earlier timing assumptions](eclipse-timing.md).

## Do the faint spectra predict new measurements?

For the neighbours TIC 89062610 and TIC 45523742 we reran the [spectral search](VLT-105.md) with nested holdouts. Withhold each group separated by a gap over one day. Select one of ten empirical templates and broadenings, a velocity centre and a signed sinusoidal amplitude on the other groups alone. Both velocity axes run from −240 to +240 km/s at 12 km/s intervals. Fit the nonnegative template scale on training data. Score held-out improvement in weighted squared error, summing 2u z − u² w for scale u, template dot product z and template norm squared w. The stationary comparison reselects its template and centre subject to zero amplitude. The moving search includes zero. We repeated the complete training and testing with one random phase shift per group in 249 replicates for each source.

| Component | Groups | Unrestricted gain | Stationary gain | Random improvements ≥ observed |
|---|---:|---:|---:|---:|
| TIC 89062610 | 36 | 6.78 | 9.25 | 28/249 |
| TIC 45523742 | 33 | 5.30 | −7.24 | 34/249 |

The first result weakens the earlier +12 km/s lead. The second often selects −24 km/s, yet 34 randomized runs give an equal or larger relative advantage. Sparse lines, large grids, overlapping training sets and non-Gaussian spectral errors preclude a secure systemic velocity. Neither wide orbit has been established. [Fold outputs](../analysis/challenges/rvgroups.csv) and [null scores](../analysis/challenges/rvnull.csv).

## Original red star

For Gaia 987859623590422784 we repeated the [long-baseline local profile fits](original-predictions.md) with third and fifth angle harmonics on Gaia only. The nominal dark-secondary result at an assumed 0.17907 solar mass primary changes from 1.324 to 1.308 solar masses. The additional cost of imposing a one-solar-mass secondary drops from 36.3 to 24.9 in χ², and to 0.44 if 2015 is omitted as well. Removing only transit 40088468935320693 again pushes eccentricity to the imposed 0.997 ceiling. The low-mass catalogue medians permit at most a photocentre mass function of 0.0893. Even that boundary gives a poor local fit. These constrained optimizations search a finite set of starting orbits and do not exclude every lower-mass or non-Keplerian alternative. The [full results](../analysis/challenges/red.csv) cannot identify the chemistry or prove a compact remnant.

## Reproduction

In analysis/ run `python3 eschecks.py`, `python3 rvhold.py` and `python3 colourcheck.py`. In analysis/original/ run `python3 redprofile.py`. The latter imports the model definitions from validation.py. The per-band comparisons are discussed with the [survey controls](../survey/follow-up.md).
