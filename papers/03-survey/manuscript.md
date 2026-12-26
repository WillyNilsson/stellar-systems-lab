# A Gaia DR4 search for neighbouring eclipse signals with distinct periods
Willy Nilsson

## Abstract
We screened 2,392,500 distinct Gaia DR4 eclipsing-binary candidate identifiers for neighbouring sources with compatible astrometry and different periods. Among 939,931 eligible sources we find 96 pairs. Displaced fields and a remapped local annulus give 0.125 and 0.50 equivalent matches per sky. Neither comparison reproduces instrumental leakage between close sources. Two previous pair catalogues cover 81 of the 96 pairs. After stronger cuts on harmonics, astrometry, separation, minimum binding mass and local density, 35 survive and 31 of those have previous pair records. We illustrate how two spatially separable eclipse signals can be persuasive even when a spectroscopic test of binding fails. The result is a reproducible candidate list and an audit of its limitations.

## 1   Scope of the search
A wide pair of two close binaries can reveal two photometric clocks at separate positions. Earlier studies identified such systems and measured their incidence [1]. The Gaia eclipse catalogues supply candidate periods and geometric light-curve models [2, 3]. We ask how many distinct clock pairs survive simple controls and which are already represented in other catalogues. We do not infer an intrinsic multiplicity fraction.

<!-- chart:survey -->
| Selection | 5 kpc only | Both | Gaia only | Neither | Total |
| --- | --- | --- | --- | --- | --- |
| Baseline | 33 | 26 | 22 | 15 | 96 |
| Stricter | 17 | 12 | 2 | 4 | 35 |
<!-- /chart -->

Figure 1. Exact counts by selection stage. Each bar spans its own sample. Blue segments show prior records in the 5 kpc and Gaia resolved-pair catalogues [4, 5]. Five of the stricter candidates were already tabulated as double-close systems by Fezenko et al. [1].

The baseline sample contains 192 distinct Gaia source identifiers. A match in a wide-pair table can establish earlier recognition of two neighbours without identifying either as a close binary. Conversely, an earlier eclipse entry for one component establishes no dynamical link to another. We keep those records separate.
---
## 2   Astrometric selection and controls
We checked the release checksums of 1,788 Gaia DR4 eclipse partitions. A main-catalogue lookup in 133 batches returned 2,388,020 distinct sources. Re-querying the remaining 4,480 against all-source astrometry recovered all of them with flags indicating absence from the main table. We exclude these rows. As a sensitivity check, 1,149 of them pass the basic astrometric requirements. Adding those sources produces three more broad pairs and no additional tight pairs. Requiring measured proper motion and parallax exceeding three formal errors leaves 939,931 sources.

For each unordered neighbour pair at 0.5-60 arcsec, we used mean parallax p in mas, angular separation θ in arcsec and proper-motion difference d in mas/yr. Projected separation s = 1,000 θ / p in AU and transverse speed v = 4.74047 d / p in km/s. The two-axis error scale u uses the quadrature sum of both stars' component proper-motion errors in place of d. It omits covariances and uncertainty in distance.

The broad screen requires s ≤ 40,000 AU, parallax disagreement within four combined errors, d below half the smaller proper motion, and v below 42.121 √(6 / s) + 1.5u. We found 215 candidates. The tighter screen requires s below 20,000 AU, parallax signal to noise at least five for each star, agreement within three errors, d below one quarter of the smaller motion, v below 42.121 √(5 / s), u below 2 km/s and maximum available RUWE below 1.6. A missing value for one component is allowed at this stage. The renormalised unit weight error (RUWE) measures the quality of an astrometric fit.

Of 99 pairs passing these cuts, 96 have a larger-to-smaller period ratio above 1.01 and more than 1% away from two. The selection used published periods, including possible aliases. The velocity thresholds are escape-speed screens using assumed total masses and projected separation. The true three-dimensional separation and speed can be larger.

## Comparison fields
We shifted a copy of the input sky by eight angular distances from 180 to 1,800 arcsec along four bearings. The ordered comparisons produced eight tight, distinct hits. Dividing by 32 shifts and two orders gives 0.125 per sky. In a separate control, we remapped squared separations of unordered 60-180 arcsec neighbours linearly into 0.5-60 arcsec, preserving relative area. Four hits divided by the area ratio of 8.001 give about 0.50. Real associations may enter the annulus. The two diagnostics are correlated and have small counts. Both displace real neighbours. Neither measures how often the light of one source is spuriously assigned to the other.
---
## 3   Candidate attrition and prior records
We changed each threshold separately and then combined the stricter conditions. The harmonic cut excludes ratios within 1% of j/k with integers 1 ≤ k ≤ j ≤ 4. The mass floor is v²s / 42.121² in solar units. A final density cut requires each member to have fewer than six other eligible sources within five arcminutes. Six is the 90th percentile for this filtered input sample. It is an imperfect proxy for photometric crowding.

| Test starting from 96 | Sky | Shift hits | Annulus hits |
| --- | --- | --- | --- |
| Remove further simple ratios | 91 | 8 | 4 |
| Separation at least 2 arcsec | 76 | 8 | 3 |
| Both RUWE present and below 1.4 | 84 | 7 | 4 |
| Parallax signal to noise at least 10 | 73 | 5 | 2 |
| Minimum binding mass below 2 solar masses | 75 | 2 | 2 |
| Combine the five cuts | 38 | 2 | 1 |
| Also restrict local density | 35 | 2 | 1 |

Table 1. Raw comparison counts before the two area or ordering corrections. The first five rows vary one rule at a time. These exploratory cuts can remove genuine systems, particularly unresolved binaries with poor single-star astrometry.

For the 5 kpc catalogue [4], we propagated Gaia positions to 2016 using proper motions and required the two components to match within 0.8 arcsec each. For the Gaia resolved-pair tables [5] we required the exact identifier pair in either order. The main table contained 51 rows for the queried primary identifiers, of which 48 involved the requested pairs. The supplementary table added none. Of 48, 36 had a common proper-motion and parallax solution, nine had different motions, and three required additional acceleration or jerk terms.

There are 59 matches to the 5 kpc table and 26 in both sets. The union is 59 + 48 − 26 = 81. Of 35 stricter candidates, 29 and 14 match respectively, including 12 in both. The five exact double-close pairs from [1] all survive. The requirement for two good RUWE values, however, removes both the ES 1056 and TIC 45523745 fields. Requiring a good single-star fit can suppress the very systems whose inner orbits produce measurable motion. These catalogues share Gaia data. Their agreement cannot be treated as independent measurements.
---
## 4   Resolving the two periods
TIC 89062612 and TIC 89062610 are 5.008 arcsec apart, or about 1,084 projected AU. They survive the strictest screen. We evaluated each fixed Gaia light-curve template against the largest homogeneous ZTF object series from 2023 onward [6]. The neighbour's template at the same timestamps provides a direct swap control. We also show STI 2097, a known visual pair outside the two comparison tables.

| Source | Period (d) | N | Own r | Swapped r |
| --- | --- | --- | --- | --- |
| TIC 89062612 | 0.326616 | 84 | 0.900 | 0.045 |
| TIC 89062610 | 1.202148 | 83 | 0.935 | 0.058 |
| STI 2097 A | 0.588862 | 109 | 0.921 | 0.193 |
| STI 2097 B | 0.626861 | 113 | 0.983 | 0.156 |

Table 2. Pearson r compares model and observed ZTF magnitudes. N counts measurements. These fields were chosen after inspection. The swap test checks which signal belongs at each location.

STI 2097 has two periods in previous catalogues. Component A has a smooth light curve and a fitted inclination near 45 degrees. Ellipsoidal variation may account for much of the modulation. Recovering two distinct signals need not imply two eclipsing binaries.

Four ESO FLAMES/GIRAFFE exposures of TIC 89062612 on 8 October 2012 show two moving line systems [7]. A circular, exposure-averaged separation curve fitted on three exposures at a time predicts the omitted points with RMS 14.1 km/s. Constant separation gives 50.1 km/s and the neighbour's ephemeris gives 98.2 km/s. The Gaia-ESO survey had already identified a double-lined candidate. Four exposures on one night cannot yield an accurate systemic velocity.

A tentative Gaia spectral solution for TIC 89062610 had a velocity centre near +12 km/s. For each of 36 held-out visit groups, we reselected template, broadening, centre, sinusoidal amplitude and scale on the other groups alone. Relative to no spectral signal, the gain in weighted squared error was 6.78 for the orbital search and 9.25 for a stationary template. In 28 of 249 randomized group-phase trials the relative advantage was at least as large as observed. The earlier velocity coincidence supplies no reliable binding evidence.

The transverse speed of 0.88 km/s is compatible with a wide orbit. A four-solar-mass pair at the projected separation has an escape speed of 2.56 km/s. Testing that scale requires both systemic velocities. Two spatially distinct eclipse signals by themselves cannot establish a bound quadruple.
---
## 5   Four fields outside the catalogue union
Two of the four most strictly selected pairs without matches are historical visual doubles. STI 2097 appears in the Washington Double Star Catalog from 1911 [10]. ES 1861, containing NN Cep, appears from 1920. For the latter, VSX lists the neighbour as an RS variable at 0.120705 days [8]. In both Gaia colour bands the nominal 0.241411-day eclipse shape has no advantage over a half-cycle symmetrization. Its binary classification warrants caution.

In the third field, both identifiers near CzeV635 belong to a wider Gaia group through uncertain links to a third source. In the fourth, TIC 224564161 and TIC 224555455 already appear individually as Gaia DR3 eclipse candidates. Their periods of 0.87867 and 0.78077 days also produce alternating minima in TESS. These are targets for testing physical association. The absence of a match in two catalogues establishes no discovery priority.

## Data, code and contributions
Release 1.1.0 [9] includes the input manifests and the selected identifiers with their cross-matches. Run verify_survey.py to recalculate the cuts on the broad samples, the two catalogue intersections and the velocity score totals. The separate survey replay rebuilds the neighbour search from 939,931 eligible entries. Full instructions and the rejected tests are included.

Willy Nilsson directed the study. OpenAI Codex assisted with archive retrieval, analysis, software and drafting. We used ESA Gaia and DPAC, GAVO, CDS, AAVSO, USNO, NASA TESS and MAST, ZTF at IRSA, and observations collected at the European Southern Observatory under ESO programme 188.B-3002(J).

## References

[1] Fezenko, G. B., Hwang, H.-C. and Zakamska, N. L. (2022). Enhancement of Double-Close-Binary Quadruples. MNRAS 511, 3881. [doi:10.1093/mnras/stac309](https://doi.org/10.1093/mnras/stac309).

[2] Mowlavi, N. et al. (2023). Gaia Data Release 3. The first Gaia catalogue of eclipsing-binary candidates. A&A 674, A16. [doi:10.1051/0004-6361/202245330](https://doi.org/10.1051/0004-6361/202245330).

[3] ESA and Gaia DPAC. Gaia DR4 documentation, eclipsing binaries. [Documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_eb/ssec_cu7var_eb_intro.html).

[4] Shariat, C. (2025). Gaia Wide Binaries (5 kpc). Zenodo. [doi:10.5281/zenodo.17957444](https://doi.org/10.5281/zenodo.17957444).

[5] ESA and Gaia DPAC. Gaia DR4 documentation, nss_resolved_pair. [Documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_resolved_pair.html).

[6] IPAC and IRSA. Zwicky Transient Facility archive. [Documentation](https://irsa.ipac.caltech.edu/Missions/ztf.html).

[7] Merle, T. et al. (2017). The Gaia-ESO Survey: double, triple and quadruple-line spectroscopic binary candidates. A&A 608, A95. [arXiv:1707.01720](https://arxiv.org/abs/1707.01720).

[8] AAVSO. The International Variable Star Index. [Documentation](https://www.aavso.org/vsx/).

[9] Nilsson, W. (2026). Stellar systems lab: archival tests of candidate hierarchical stars. Zenodo, version 1.1.0. [doi:10.5281/zenodo.25645229](https://doi.org/10.5281/zenodo.25645229).

[10] US Naval Observatory. The Washington Double Star Catalog, VizieR B/wds. [Documentation](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=B/wds).
