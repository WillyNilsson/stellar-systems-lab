# Could observing geometry imitate a long orbit?

The astrometric case for another body in ES 1056 B survives a relative-position check. The velocity evidence is more sensitive to assumptions. These tests reuse the same Gaia observations. Their agreement cannot count as new observations.

## Compare the two stars in the same scan

A and B in [ES 1056](ES-1056.md) are 4.775 arcseconds apart. For 81 pairs of usable transits, observation times differed by at most 2.59 seconds and scan directions by at most 0.000014 radians. We subtracted the along-scan offsets before fitting a position, proper motion, differential parallax and third and fifth angle harmonics. The approximation uses B's scan direction and parallax factor for the difference. This can suppress common pointing errors. A position error specific to B could remain. The Gaia data for B have no flagged multipeak or blended transits in this table.

| Model | A | B | B minus A |
|---|---:|---:|---:|
| Position, drift, annual parallax and angle terms | 0.044 | 0.459 | 0.457 |
| Add the 6.635 d period and its first harmonic | 0.044 | 0.500 | 0.501 |
| Add only the 1,121 d orbit | 0.045 | 0.091 | 0.100 |
| Add both | 0.049 | 0.101 | 0.112 |

Entries are RMS errors in milliarcseconds, leaving out each of 36 groups separated by gaps over three days. We refit the linear coefficients. Nonlinear parameters of the long orbit are fixed at Gaia values inferred from the full series. Holding them fixed makes this a conditional diagnostic. A local fit freeing period, eccentricity and phase gave 1,117.7 days on B and 1,121.7 days on B minus A. A alone had no comparable improvement. The fitted long axis in the difference was 0.767 mas, close to the catalogue's 0.784 mas.

### Can the 6.635-day binary be that large?

The velocity separation gives an approximate lower mass of 2.91 solar masses for the two stars together, assuming the measured line tracks represent the two centres of mass. By Kepler's third law, that mass gives a relative orbital semimajor axis of 0.099 AU. Even at 10 solar masses the result is 0.149 AU. The long-period photocentre semimajor axis is 0.784 / 1.442 = 0.544 AU. A changing flux ratio between the two inner stars can only move their combined light centre between them. The 6.635-day orbit has low eccentricity, about 0.108. This simple scale comparison also disfavors a short-period displacement masquerading as the larger motion. Blending with another source or instrumental errors are separate possibilities.

The long-period mass function from the photocentre is 0.0171 solar masses. Treating the photocentre as the inner binary's centre of mass and using 2.91 solar masses gives about 0.59 solar masses for a dark third body on this side. Light from that body or a different inner mass changes the inference. This value alone cannot identify the object.

## Search for other periods

For each source we added projected circular orbits at 501 trial frequencies from 1/5,000 to 1/60 per day. All trials include annual parallax, two directions of drift and the third and fifth scan-angle harmonics. We repeated the search with quadratic and cubic drift. The fit uses transit averages and an error floor of 0.08 mas. We flipped the signs of residuals in three-day groups 2,500 times and repeated the full frequency scan, projecting out the baseline on every run.

| Star | Approximate peak across drift models | Fraction of remaining weighted sum of squares explained |
|---|---:|---:|
| ES 1056 B | 1,082 d | 94% |
| TIC 45523745 | 918–947 d | 90–91% |
| Carbon pair A | 1,261–1,376 d | 94–97% |
| Carbon pair B | 1,211–1,680 d | 66–77% |

No simulated maximum matched the observed value in these four sources under any of the three drift orders. These are selected cases. The controls ES 1056 A and TIC 45523742 yielded much less stable or weaker signals. The coarse circular search is deliberately different from a full eccentric fit. The period of [carbon pair B](carbon-pair.md) is particularly sensitive to the drift assumption. This reinforces the detection of non-linear motion while limiting what can be said about its precise period.

## Test the predicted velocity of ES 1056 B

These tests use the shared shift of both sets of lines. We fit an intercept and a term proportional to signed line separation. The prediction uses the derivative of the long-period sky orbit and the sign preferred by the velocity data. Each velocity group separated by gaps greater than two days is withheld in turn. The two-sided sign test compares the absolute partial correlation to group-wise residual sign flips. The phase count compares that same statistic with the orbit shifted in 1,000 equal steps over one cycle, including the actual phase. The scan-angle terms are the sine and cosine of twice the angle measured in a nearby astrometric transit. The line-shape training set is held fixed.

| Subsample | Visits / groups | RMS without → with prediction, km/s | Flips as strong out of 10,000 | Phases as strong out of 1,000 |
|---|---:|---:|---:|---:|
| Outside profile training | 19 / 13 | 4.22 → 2.25 | 27 | 4 |
| Also separated from training by over two days | 16 / 11 | 3.33 → 2.34 | 45 | 8 |
| Outside training, no deblending | 9 / 6 | 5.85 → 2.49 | 1,265 | 2 |
| Outside training, with angle terms | 18 / 12 | 3.29 → 2.89 | 786 | 3 |
| All angle-matched visits, with angle terms | 27 / 20 | 2.74 → 2.97 | 5 | 4 |

The last comparison **gets worse** at the full predicted amplitude. Allowing a free scale gives 0.46 times the expected amplitude and 2.21 km/s RMS. The angle-matched test is less persuasive than the first test. These diagnostics measure different aspects of the signal. Few independent groups, changes in blending, shared instrument geometry, sign choice, selection of systems and reuse of the short orbit preclude converting them into probabilities of a fifth star.

## Reproduce

From the analysis directory run `python3 relative86.py`, `python3 wobbletest.py` and `python3 esstress.py`. The latter reads the profile centres produced by `outertest.py`. The detailed [relative-position fits](../analysis/relative86.csv), [drift runs and controls](../analysis/wobblecheck.csv), [velocity tests](../analysis/rv/esstress.csv) and [physical scale calculations](../data/results/relative86.txt) include the less favorable results.
