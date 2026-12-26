# A carbon dwarf in Gaia quadruple candidate 591
Willy Nilsson

## Abstract
Candidate 591 in Islam's catalogue of wide astrometric binaries contains a star classified as carbon-rich by the FAST spectrograph survey. Its absolute G magnitude of 7.15 supports a dwarf classification. At the observed Gaia cadence, the two full time series favour Keplerian motion over cubic drift. Removing the last quarter of the neighbour's visits erases that distinction. With a 0.62 solar mass primary and negligible companion light, the carbon dwarf's inferred companion mass is 0.59 solar masses. Two unresolved dwarfs could reproduce that motion if each were one magnitude fainter than the adopted sequence. The available data establish neither a white dwarf nor gravitational binding of the wide pair.

## 1   Identity and prior work
Islam [1, 2] already listed these sources as a possible 2+2 system. We compared the 1,849 distinct identifiers in that catalogue's 925 pairs with 43,574 entries in Table 2 of Roulston et al. [3]. Only A matched by exact identifier. A search by coordinates placed the same entry 0.18 arcsec from A. The match associates an existing classification with a previously proposed hierarchy.

| Component | Gaia source identifier | Period in Gaia (days) | Parallax (mas) |
| --- | --- | --- | --- |
| A · carbon | 1406625501955834368 | 1,272.8 ± 12.7 | 1.585 ± 0.030 |
| B · neighbour | 1406625536315572608 | 1,703 ± 119 | 1.620 ± 0.036 |

Table 1. Values from row 591. The components are also TIC 219503670 and TIC 219503667, respectively. Their angular separation is 11.775 arcsec.

In [Table 2 of their catalogue](https://content.cld.iop.org/journals/0004-637X/982/2/184/revision1/apjadba53t2_mrt.txt), Roulston et al. give the 6 May 2024 FAST observation of A their highest visual score, 5. We rely on that published classification. The original optical spectrum was unavailable for inspection. The dwarf inference uses apparent G = 16.145 and the orbital parallax, before dust and zero-point corrections.

The hypothesis of interest is that a companion once enriched the carbon dwarf and left a faint remnant. The candidate would then allow a comparison with a nearby star that may have shared its initial composition. This single catalogue overlap cannot establish an occurrence rate or priority.
---
## 2   Separating a cycle from curvature
We reduced Gaia DR4 along-scan CCD positions to inverse-variance weighted means per accepted transit [4]. There are 69 visits for A and 73 for B. Every model contains two coordinates, two proper motions, parallax and third and fifth angular harmonics of the scan direction. A smooth alternative adds sky-plane terms through second or third order in time. A competing orbit projects cos E − e and √(1 − e²) sin E onto the scan with four free coefficients. E solves Kepler's equation.

For each cadence we compared the minimum weighted residual sum of squares for a cubic with the best of 4,525 orbital shapes. The grid crosses 181 logarithmically spaced periods from 200 to 6,000 days with one circular shape and eight phases at each of e = 0.25, 0.50 and 0.70. We add a 0.08 mas independent floor and a shared 0.12 mas offset per group, starting a new group at gaps above two days. The gain includes the benefit of searching many shapes.

<!-- chart:carbon -->
| Sample | Visits | Gain | Cubic 99% |
| --- | --- | --- | --- |
| A full | 69 | 374.1 | 10.5 |
| A early | 51 | 56.7 | 10.9 |
| B full | 73 | 51.2 | 9.3 |
| B early | 54 | 6.2 | 14.1 |
<!-- /chart -->

Figure 1. Gain in weighted squared error over cubic motion. Each vertical orange mark is the 99th percentile from 512 cubic simulations at that cadence. B falls below the threshold when the calculation uses only its first 54 visits.

We simulated new noise around the full-data cubic and the full-data locally fitted orbit. We repeated the grid search on each entire series and its first three quarters. No full-data cubic trial matched either observed gain. For B's shorter series, 138 of 512 did. The early observed period hit the 6,000-day cap. The same shortened cadence detected only 31 of 512 injected orbits above the cubic threshold. Weak early performance is therefore compatible with a real orbit.

With all visits, the grid recovered a period within 15% of the injection for 512 of 512 trials on A and 414 of 512 on B. The grid maximum, the continuous optimum and the marginalized period below are different estimators. None of these trials samples the full population of unrelated stars or instrumental faults.

We also made a backward prediction, fitting the later visits alone. For B, the root mean square error on the earliest 18 visits increased from 0.718 mas with a single-star model to 0.887 mas with an orbit. For A, the analogous errors on 17 visits fell from 0.800 to 0.197 mas.
---
## 3   What the light permits
We integrated over log-uniform period on the grid's range, uniform phase and uniform area in the disk (e cos φ, e sin φ) up to e = 0.8. We used independent zero-centred Gaussian priors of width 1 mas on projected orbital coefficients and on additional drift coefficients with time in 1,000-day units. Common nuisance terms were projected out after whitening. The standard calculation includes the 0.08 mas floor without the group term.

Two importance samples of 16,384 draws each combine the prior with a local Student t proposal. We varied the amplitude prior, eccentricity weighting, scan harmonics and noise. The smallest natural log marginal likelihood advantage over the best smooth competitor across seven variants was 143 for A and 16 for B. These are conditional comparisons within a limited model set.

| Quantity | A | B |
| --- | --- | --- |
| Period, days | 1,268 (1,238-1,299) | 1,826 (1,596-2,537) |
| Photocentre mass function | 0.141 (0.116-0.172) | 0.0178 (0.0112-0.0298) |
| Companion if dark | 0.592 (0.537-0.653) | 0.229 (0.190-0.284) |
| Velocity semi-amplitude | 10.2 (9.5-10.9) | 4.91 (3.95-6.65) |

Table 2. Medians and central 95% model intervals. Masses are solar and velocities are in km/s. Visible masses are fixed at 0.620 and 0.593. Increasing the error floor to 0.20 mas moves the upper period limit for B to 3,888 days.

For constant light, Kepler's law gives f = (a₀ / ϖ)³ / P² = (M₁ + M₂) |M₂ / (M₁ + M₂) − β|³. The angular photocentre semimajor axis a₀ and parallax ϖ use the same units, P is in years and β is the secondary fraction of G flux [5]. At β = 0 the published A orbit gives 0.584 solar masses for the companion. Table 2 propagates the refitted coefficients. At the same primary mass, a companion contributing 5% of the light would require 0.679 solar masses on the published orbit.

We tested one or two ordinary companions with individual masses 0.09-0.90 in 0.005 steps on the [2022.04.16 dwarf sequence](https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt) [6]. Companions may supply at most half of G and less than all of Ks. At the adopted primary mass, the median maximum f was 0.028 for one dwarf and 0.094 for two. Neither reached the required scale in 8,192 draws. Dimming both dwarfs by one magnitude in each band made 7,919 draws feasible. This artificial shift tests sensitivity to the assumed sequence. Its frequency in real stars is unknown. A carbon-rich primary may itself deviate from an ordinary photometric mass calibration.
---
## 4   Limits on identification and binding
The pair's median transverse speed in our independent orbit fits is 0.435 km/s. At the projected separation of about 7,350 AU, a total of two solar masses gives an escape speed near 0.69 km/s. The median line-of-sight speed still allowed is 0.54 km/s. At 1.5 times the projected separation the allowance falls to 0.36 km/s. The calculation uses a common mean distance and sets the allowance to zero when the sky speed already exceeds escape. This is a necessary energy test under assumed geometry.

For a relative radial speed of 0.5 km/s, the energy criterion holds in 5,209 of 8,192 draws at projected separation and 856 at 1.5 times that separation. Neither geometry permits 1 km/s in any draw. These fractions describe fixed scenarios. The data supply no probability distribution for the true depth or radial speed.

[DESI DR1](https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/sv3/bright/99/9994/) classifies B, target 39633166985597561, as a K star [7]. Three individual velocities of +8.95, +9.39 and +9.73 km/s span only six days. For A, the Gaia aggregate of +6.8 ± 13.7 km/s cannot resolve the sub-km/s scale. Neither component has the required orbit-averaged velocity. The predicted inner velocity amplitude for A is roughly twenty times the wide pair's remaining radial allowance. One apparent velocity match would be inconclusive. Multi-epoch velocities sampling both inner orbits could falsify the association.

Roman commissioning programme 1022 provides distinct prism traces on WFI14 [8]. The prism and F158 image are MAST records 455486420 and 455486427 from 12 November 2026. With both targets excluded, the edges predicted from 37 field stars move the nominal 1,550 nm samples to about 1,565 and 1,559 nm. Jump flags affect the cores. We do not infer abundances or a companion type from the prism. The evidence supports a carbon dwarf with a faint companion in a candidate hierarchy. It leaves the mass-transfer history open.

## Data, code and contributions
Release 1.1.0 [9] includes the test plan, archive identifiers and alternative fits. Run verify_carbon.py for the row match, published zero-light mass and independent grid calculation on the measured visits. Scripts orbitcompare.py, inject.py, companion.py and romanfield.py reproduce the extended analyses. The full cross-match and stellar grid need their cited parent tables. The summary replay cannot validate the original FAST spectrum.

Willy Nilsson directed the investigation. OpenAI Codex assisted with archive retrieval, software, analysis and drafting. This study uses ESA Gaia and DPAC products, FAST catalogue classifications, DESI DR1 and NASA Roman observations from MAST at STScI. Programme credits and the DESI acknowledgement accompany the data release.
---

## 5   Interpreting a null count

For each full series, zero of 512 cubic simulations equalled or exceeded the measured gain. If the probability of matching or exceeding that fixed threshold in a new simulation is p, the chance of zero exceedances is (1 − p)^512. Setting this to 0.05 gives a one-sided 95% upper limit of 0.5834% for each source separately.

This calculation measures Monte Carlo uncertainty conditional on the fitted cubic, adopted noise, visit times and search grid. The two targets were selected after seeing their catalogue orbits. The limit cannot be used to assign odds to a white dwarf, to physical binding, or to the reality of a fourth star.

## References

[1] Islam, M. R. (2026). Wide pairs of astrometric binaries in Gaia DR4: A catalogue and an excess of 2+2 quadruples. [arXiv:2612.21015](https://arxiv.org/abs/2612.21015).

[2] Islam, M. R. (2026). Wide pairs of astrometric binaries in Gaia DR4: catalogue, samples and code. Zenodo. [doi:10.5281/zenodo.25563402](https://doi.org/10.5281/zenodo.25563402).

[3] Roulston, B. R., Leonhardes-Barboza, N., Green, P. J. and Portnoi, E. (2025). Carbon Stars from Gaia Data Release 3 and the Space Density of Dwarf Carbon Stars. ApJ 982, 184. [doi:10.3847/1538-4357/adba53](https://doi.org/10.3847/1538-4357/adba53).

[4] ESA and Gaia DPAC. Gaia DR4 documentation, nss_two_body_orbit. [Documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_two_body_orbit.html).

[5] Hallakoun, N. et al. (2024). A Deficit of Massive White Dwarfs in Gaia Astrometric Binaries. ApJL 970, L11. [doi:10.3847/2041-8213/ad5e63](https://doi.org/10.3847/2041-8213/ad5e63).

[6] Pecaut, M. J. and Mamajek, E. E. (2013). Intrinsic Colors, Temperatures, and Bolometric Corrections of Pre-Main-Sequence Stars. ApJS 208, 9. [doi:10.1088/0067-0049/208/1/9](https://doi.org/10.1088/0067-0049/208/1/9).

[7] DESI Collaboration et al. (2026). Data Release 1 of the Dark Energy Spectroscopic Instrument. AJ 171, 285. [doi:10.3847/1538-3881/ae4c43](https://doi.org/10.3847/1538-3881/ae4c43).

[8] STScI. Commissioning Data Considerations, Roman User Documentation. [Documentation](https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets/commissioning-data-considerations).

[9] Nilsson, W. (2026). Stellar systems lab: archival tests of candidate hierarchical stars. Zenodo, version 1.1.0. [doi:10.5281/zenodo.25645229](https://doi.org/10.5281/zenodo.25645229).

## Observational credits

We thank the Tohono O’odham Nation for permitting astronomical research at I’oligam Du’ag (Kitt Peak). The [DESI acknowledgement](https://data.desi.lbl.gov/doc/acknowledgments/) is supplied in full with this manuscript and in the data archive.
