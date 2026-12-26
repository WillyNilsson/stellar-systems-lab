# A Gaia orbit predicts eclipse timing in TESS

**TIC 45523745, Gaia 5316825163457537024** is an eclipsing binary with a 2.399003-day period. Gaia also measures its position moving around a [903.6 ± 3.9 day orbit](https://gams-triage.org/object/5316825163457537024/). The [Gaia mass table](../analysis/rv/sm_96.csv) already treats the inner pair as multiple when modeling the larger orbit. The useful additional test is whether the long orbit predicts the timing of the eclipses in an independent telescope.

![The Gaia-predicted delays and TESS eclipse measurements](../figures/eclipse-timing.png)

## Test and result

Light from an eclipsing binary takes longer to arrive when that pair is on the far side of its outer orbit. Gaia's published photocentre orbit gives a predicted delay curve. The overall scale of that prediction assumes that the light centroid follows the eclipsing pair. A luminous third body can shift the centroid. Other physical timing effects can add to this delay.

1. Use Gaia periods and light-curve templates to separate the two sources' variability in calibrated 9 × 9 pixel [TESScut images](https://mast.stsci.edu/tesscut/). Select quality-zero cadences with finite measurements. Model both periods at once and compare the position of each modulation with the Gaia sky positions. The measured position differences point the right way in all nine usable sectors. Their vector discrepancies range from 0.033 to 0.131 pixel, against separations of 0.70 to 0.73 pixel.
2. Remove the fast neighbour's variation from the aperture light curve using a harmonic fit outside the longer eclipses. Fit each eclipse with a symmetric generalized Gaussian, a slope, a baseline and finite exposure integration. Use the same quality cuts across seasons. Keep measurements with a depth-to-residual ratio above four, formal timing error below 240 seconds and fitted width between 0.46 and 1.68 times the starting scale.
3. For each of the two kinds of eclipse, calculate one median timing residual per sector. Each sector has equal weight. Subtract an epoch and a constant-period correction. Compare against the signed light-travel prediction fixed by Gaia, allowing only the same two linear terms. Check both orientations because a sky orbit alone leaves the sign ambiguous.
4. For validation, leave out one observing season at a time. The groups are sectors 8/9/10, 35/36, 62/63 and 89/90. Choose the better of the two orientations on the remaining seasons alone. Every training set prefers the same sign. The result is a retrospective check of a selected target. It is not a blind search for a third body.

| Timing model | Primary RMS | Secondary RMS | Primary held-out RMS | Secondary held-out RMS |
|---|---:|---:|---:|---:|
| Epoch and constant period | 135.6 s | 138.8 s | 353.4 s | 348.9 s |
| Quadratic trend | 52.0 s | 64.6 s | 117.3 s | 67.2 s |
| Gaia delay | **24.0 s** | **30.4 s** | **56.0 s** | **57.6 s** |
| Opposite orientation | 250.0 s | 252.3 s | 652.0 s | 644.1 s |

There are 92 primary and 85 secondary times, reduced to nine sector medians for each. They sample four seasons. The two sets share instrumental effects and the same observing windows. The observations do not cover the largest predicted troughs in the plot.

**Checks against overinterpretation.** The preferred scale fitted freely is 1.18 or 1.21 times the simple photocentre amplitude. Moving the outer orbit through a full cycle with the scale fixed, 6.05% of the tested primary phases and 5.50% of the tested secondary phases fit at least as well as Gaia's published phase. The best shifts are about 0.035 and 0.031 cycle. These percentages describe phase sensitivity within one family of models. They are not probabilities of an accidental discovery. Varying the aperture preserves the main result. A second method comparing reflected eclipse wings in the unfiltered data gives 32.6 s held-out RMS for primary eclipses, while 107.8 s for secondaries is nearly tied with the quadratic trend at 108.7 s.

**Astrometry.** A separate fit to the first 59 Gaia visits recovers 901.6 days. On the final 20 visits, RMS is 0.041 mas with that orbit versus 0.405 mas for parallax, position and proper motion alone. This is a stability check on the Gaia data, distinct from the TESS timing test.

**Timing standard.** The calculation removes the cutout's supplied barycentric correction and approximates the target-specific correction using Earth's barycentric position. It converts TDB to Gaia's TCB convention. The spacecraft's displacement from Earth is omitted in this approximation. Its light-time contribution can be of order one second. [Sector 37](https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=130.78150008&dec=-56.02507599&x=9&y=9&units=px&sector=37) starts at detector column 19 and falls in the 44-column collateral region described in [NASA's TESS data product guide](https://ntrs.nasa.gov/api/citations/20205008729/downloads/EXP-TESS-ARC-ICD-TM-0014-Rev-F_v2.pdf#page=44). Its near-zero signal is uninformative.

## Why the whole group remains uncertain

The second star, **TIC 45523742, Gaia 5316819287942275072**, is itself a 0.242928-day eclipsing binary. At 14.83 arcsec separation the projected distance is about 10,160 AU. The stars have similar proper motions and their parallaxes differ by 1.39 combined formal errors. They are already a catalogue wide pair. Their transverse velocity difference is about 0.17 km/s.

But Gaia lists −5.20 ± 2.34 km/s for A and +101.45 ± 15.82 km/s for B. If these were their systemic velocities the wide association would be impossible. The [fainter record](../analysis/rv/sv_96.csv) reports an outlier probability of 0.74 and no systemic-velocity flag. The [38 epoch entries](../analysis/rv/s96_2.csv) lack measurements, with reason 2048. [Gaia's documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_epoch_parameters_single.html) identifies bit 11 as a velocity the pipeline did not supply, including faint targets. The underlying [epoch spectra](../analysis/rv/spec96_2.csv) are available, but a phase-dependent calcium-line search admits several velocities. We have no defensible way to turn that into a precise systemic velocity.

The best claim is that **the bright triple passes a TESS timing check**. Association with the second binary remains open. ES 1056 has stronger velocity evidence for an association of this kind.

## Reproduce

The [individual fitted times](../analysis/etv.csv), [alternate timing estimates](../analysis/alternative.csv), [sector statistics](../analysis/seasons.csv), [aperture comparison](../analysis/timing.csv), [phase scan](../analysis/phasecheck.csv) and [MAST requests](../data/tess-sources.csv) are included. From analysis/ run `python3 etv.py`, `python3 alternativetime.py`, `python3 evaltiming.py`, `python3 clocktest.py` and `python3 clockfig.py`. The unfiltered and filtered aperture time series needed for these steps are included.
