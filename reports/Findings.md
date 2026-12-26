# What is Gaia 987859623590422784?

**Best working description** — A faint red dwarf with strong evidence of curved sky motion and a plausible massive, faint companion. Its atmospheric chemistry and the nature of the companion remain open. The most useful question for a specialist is why two mass models give such different answers for this source.

This is an earlier analysis. See the [subsequent Gaia velocity test](original-RVS.md) and [living research log](../LOG.md). I missed two exact-ID mass entries in the first review. The object was already catalogued as a binary candidate. Neither entry is a dedicated spectroscopic identification.

2MASS J07044346+5442480 · RA 106.181004° · Dec +54.713402° · G ≈ 17.4 · approximately 194 pc using the joint fit. [2MASS lookup](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/246/out&-c=106.181004%20%2B54.713402&-c.rs=5)

## Why the masses disagree

| Source | Visible mass | Companion mass | Interpretation |
|---|---:|---:|---|
| [Gaia DR3 binary masses](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/360/binmass&-c=106.181004%20%2B54.713402&-c.rs=2&-out.all&-out.max=5) | 0.259 | 1.586 (0.892–3.663) | Zero G-band companion flux |
| [Bailer-Jones et al. catalogue](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/A%2BA/708/A249/table1&-c=106.181004%20%2B54.713402&-c.rs=2&-out.all&-out.max=5) | 0.194 | 0.092 (0.005–0.100) | Stellar mass–light model |
| Exploratory longer-baseline fit | 0.179 / 0.219 / 0.250 | 1.324 / 1.379 / 1.420 | Three assumed primary masses, negligible secondary light |

Masses in solar units. Parentheses are catalogue 16th–84th percentiles. The three refit values illustrate sensitivity to one assumption only. The catalogues reuse Gaia data. [Paper](https://arxiv.org/abs/2603.03036) and [author’s correction](https://bailer-jones.www3.mpia.de/gdr3_nss_mass_inference.html) explain the inference and a printing problem with the physical semimajor axis and its uncertainty. The author says the calculations were unaffected. I used the original Gaia orbital coefficients to check the scale.

Gaia measures the centre of light. For two objects with constant flux, in AU, years and solar masses,

    f = (a_phot / parallax)^3 / P² = (M1 + M2) × |M2/(M1 + M2) − β|³

Here the two angular quantities use the same units and β is the secondary’s fraction of total G light. The [DR3 orbit](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/357/tbooc&-c=106.181004%20%2B54.713402&-c.rs=2&-out.all&-out.max=5) gives 18.84 mas / 5.122 mas = 3.68 AU, P = 2381 ± 759 days, e = 0.693 and f ≈ 1.17. The longer fit gives f ≈ 1.03.

**A useful falsification test.** At the low-mass catalogue medians, β ≈ 0.061 gives f ≈ 0.005. Even allowing any β from zero to one gives at most 0.089. Those two masses cannot produce the fitted wobble if its scale is right. Combining marginal medians does not reproduce a joint posterior. This check flags a source worth reviewing, without establishing which inference failed. A wrong orbital scale, blending, variable light or a more complex system could invalidate the comparison.

## How much of the orbit can we trust?

I matched all 71 uploaded Gaia epoch records to a fresh ESA retrieval and used the 68 marked usable. The [GAMS entry](https://gams-triage.org/object/987859623590422784/) reports a poorly constrained roughly 33-year solution of significance 1.83. The usable scans span only 4.9 years. DR3 and DR4 overlap.

![Period tests](Orbit.png)

I fixed the period, refitted the other parameters locally and compared weighted residual sums including any prior penalties. Lower is better **within each row**. The first row approximates the early time coverage using later processing.

| Data | 6.52 yr | 20.59 yr |
|---|---:|---:|
| 35 Gaia scans through May 2017 | 26.37 | 26.64 |
| 68 Gaia scans | 121.64 | 50.37 |
| Gaia plus 15 two-coordinate positions from PS1, ZTF and 2MASS | 286.43 | 75.92 |

Early coverage barely distinguishes the periods. Longer coverage strongly disfavors the short solution under these assumptions. Joint values at 15, 25 and 33 years are 79.79, 76.75 and 79.46. The decimals describe one local fit. They overstate the precision of the period.

* Reference fit gives e = 0.9025, closest approach around 2015.94, angular semimajor axis 39.10 mas and parallax 5.101 mas plus an assumed 0.057 mas correction. Adopted Gaia error floor 0.15 mas, PS1/ZTF seasonal floors 4/7 mas, survey offset priors 12 mas and ZTF drift prior 1.2 mas/yr. Ground positions come from the supplied data.
* Correlated visit errors, colour, robust fitting, one scan per visit and omitting the parallax correction yield roughly 1.32–1.36 for a 0.179 primary. Extra scan-angle harmonics give 1.46. These are exploratory checks without a full instrument calibration.
* Removing transit 40088468935320693 pushes e to the 0.997 fitting boundary. The upper mass is fragile. Removing all 2015 data allows 1.0 solar mass at just 0.92 extra χ². A 0.6 companion costs about 23 more under that test. These are conditional comparisons, without calibrated confidence levels.
* Five [DSS plates](https://archive.stsci.edu/cgi-bin/dss_form) from 1954 to 1996 were checked separately against 49–55 local Gaia reference stars propagated to the exposure dates. The 1954 red position is (+748, −967) mas east/north against (+816, −908) predicted, with 143/110 mas reference scatter. The 1989 north residual is about −201 mas against 86 mas scatter. Plate systematics and scatter limit discrimination. Plates did not enter the fit.

## A comparison star changes the chemistry question

![Comparison spectra and colours](Spectra.png)

Among 1,575 nearby stars within 0.15 mag of BP−RP = 2.259 and 0.75 mag of absolute G = 10.96, the median 2MASS J−K was 0.788. The reddest, [Gaia 2098583491128758400 / 2MASS J18473565+4059444](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/246/out,I/355/gaiadr3&-c=281.89885568%20%2B40.99542564&-c.rs=5), has 1.068 ± 0.035 versus 1.083 ± 0.056 for the target. They overlap within errors. This colour-selected comparison does not establish a population frequency or classify either star.

| Gaia flux ratio | Target | Comparison |
|---|---:|---:|
| DR3 690/750 nm | 0.523 | 0.531 |
| DR4 690/750 nm | 0.505 ± 0.024 | 0.513 ± 0.006 |
| DR4 640 nm vs mean of 620 and 660 | 0.843 ± 0.036 | 0.823 ± 0.009 |
| DR4 930 nm vs mean of 900 and 960 | 0.962 ± 0.057 | 0.882 ± 0.015 |

GaiaXPy basic calibration with propagated DR4 coefficient correlations. The 930 nm difference is modest given the errors. Two releases share observations. The broad 690 nm trough is real in both stars but does not identify zirconium oxide.

I also screened 102,540 unique DR3 sampled spectra, smoothing with a 4 nm Gaussian σ, scaling to mean flux at 740–850 nm and comparing RMS differences at 600–950 nm. Closest was 41245434234035968 at 0.0565 versus 0.0488 for the DR4 comparison star. Comparing both stars entirely in DR3 gives 0.0498. The bulk sample is regional and brightness selected. Only eight of the 1,575 colour peers overlapped it. Broader targeted downloads timed out. This is a similarity search, with substantial selection and calibration biases.

### Does infrared light support high carbon relative to oxygen?

I extracted the [official SPHEREx DR1 cubes](https://irsa.ipac.caltech.edu/data/SPHEREx/docs/overview_dr1.html) using four central pixels and a median sky annulus of 4–10 pixels, without aperture correction. The target had 100 usable channels of 102. Median absolute fractional disagreement with the custom extraction was about 10.5%. The two reductions share observations. Band/continuum ratios near 1.9, 2.7 and 3.1 μm were approximately 1.01, 1.16 and 1.26 versus 0.99, 1.02 and 1.02. The weak 1.9 μm depression merits follow-up. The longer-wavelength differences make claims of absent molecules unsafe.

I compared 2,870 positive [SPHINX spectra](https://zenodo.org/records/11391814) for cool dwarfs against channel fluxes, approximating channel responses with Gaussians and fitting a free scale. Each logarithmic wavelength bin has equal weight. Lower log-flux RMS is better. These scores are descriptive. [Atmosphere model paper](https://arxiv.org/abs/2206.12010)

| C/O grid point | 0.3 | 0.5 | 0.7 | 0.9 |
|---|---:|---:|---:|---:|
| Custom target | .140 | .130 | .118 | .108 |
| Target cube, source flag only and ≥4 hits | .177 | .165 | .148 | .133 |
| Comparison cube, same cuts | .118 | .103 | .086 | .073 |

All three custom passes favour the upper grid edge, as do the two supplied carbon dwarf controls. Ordinary M and subdwarf controls favour 0.3. **0.9 is a grid boundary, not a measured abundance.** Metallicity, slope and reddening matter. An illustrative extinction trial at A_V = 1 mag nearly ties 0.7 and 0.9 (.1084 vs .1081). That trial does not measure extinction along this sightline.

[Van Eck et al.](https://www.aanda.org/articles/aa/pdf/2017/05/aa25886-15.pdf) motivate the dwarf S hypothesis. [High C/O models](https://academic.oup.com/mnras/article/455/4/3824/1261348) illustrate classification ambiguities. I found no verified later confirmation of a dwarf S star in the searches, including [LAMOST DR9](https://arxiv.org/abs/2204.06200) and [DR10](https://arxiv.org/abs/2305.09294), which focus on evolved stars. ADS full-text coverage was incomplete. A claim of priority would be premature.

## Other checks and remaining gaps

See [the archive searches and links](original-archives.md) and [the ground-observation prediction check](original-predictions.md).

* **Variability.** TESS sectors 20, 47, 60 and 73 are crowded. A G = 14.70 neighbour lies 38.7 arcsec away. Estimated target flux can change sign with the assumed image width. A 4.354-day eclipse candidate in sectors 47 and 73 failed phase and held-out sector tests. The 879 ZTF r measurements show only a 1.7 millimag sinusoid there. A 1.035-day signal tracks limiting magnitude. No reliable eclipse or rotation period emerged. Shallow events remain possible.
* **Archives.** The [MAST portal](https://mast.stsci.edu/) cone returned 14 imaging records and no HST/JWST. A separate centre search returned zero with a working control. Keck, Gemini, Nordic Optical Telescope, ESO and DESI searches yielded no matching classification spectrum. MMT Hectospec/Hectochelle and LAMOST DR10–12 low/medium spectrum services returned valid empty tables. SDSS DR19 returned headers only. CAHA and Euclid queries gave no match. ING gave a weaker “No data” response. NOIRLab metadata and IRSA image records did not supply a classification. Offset slit placements, unindexed observations and proprietary data remain possible.
* **Unresolved searches.** Strasbourg SIMBAD and some GTC, LBT, UKIRT and LAMOST DR13 requests failed. The [later Harvard mirror response](../analysis/prior/combined.csv) contained no entry in the six-arcsecond search around the red star. Those are unknowns. eROSITA’s public footprint in question misses this direction. No inference follows from it. The evidence bundle records queries, including unsuccessful ones.
* **Evolution.** At the reference fit and assumed masses the relative semimajor axis is roughly 8.6–8.9 AU and periastron 0.84–0.87 AU. For a circular progenitor with sudden symmetric mass loss and no kick, e = mass lost / final total mass would require roughly 1.36–1.51 solar masses ejected. This makes a neutron star scenario worth testing but supplies no chemical evidence. Slow isotropic wind loss alone would preserve eccentricity, leaving a white dwarf scenario needing an explanation for the high e. A close double remnant is another possibility. A rough coplanar prograde stability calculation would put the inner pair inside about 0.14 AU. These are simplified consistency checks, without a full binary evolution calculation. [Gaia companion context](https://arxiv.org/abs/2405.00089) · [Wind evolution](https://arxiv.org/abs/1603.06593) · [Triple stability](https://academic.oup.com/mnras/article/494/4/5298/5825376)

## What would actually change the answer?

1. Ask for an independent orbit fit checking the 2015 transit, scan directions, ground-survey offsets and the conflicting catalogue masses. The 15–33 year solutions diverge by about 56 mas eastward in predicted position by 2030. The forecast file excludes annual parallax.
2. Seek a telluric-corrected optical spectrum over roughly 600–1000 nm, ideally of both stars. Compare several ZrO bandheads with TiO and CaH, check C₂/CN and seek independent evidence of heavy-element enrichment. One broad depression is insufficient.
3. Start a precise radial-velocity series. The tested orbits predict absolute changes from 2027 to 2030 ranging from about 0.23 to 6.1 km/s. One velocity alone cannot determine the orbit.

The most productive public request is an audit of the mass discrepancy and a lead on spectroscopy. No claim of a neutron star, dwarf S classification or discovery is justified yet.
