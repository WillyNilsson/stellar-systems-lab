# Robustness and prior records for the eclipse-pair screen

The [original screen](README.md) selected 96 pairs. Applying stricter cuts leaves 35. **At least 81 of the 96 and 31 of the 35 already have a pair entry** in one or both of the comparison resources below. Those records do not necessarily describe the eclipse signals. The remaining systems cannot be labelled discoveries on this basis.

## How many survive?

| Selection | Observed | Ordered displaced hits / 64 | Local annulus hits / about 8 |
|---|---:|---:|---:|
| Baseline with distinct periods | 96 | 8 / 64 | 4 / 8 |
| Remove further simple ratios | 91 | 8 / 64 | 4 / 8 |
| Require separation ≥ 2 arcsec | 76 | 8 / 64 | 3 / 8 |
| Both RUWE present and below 1.4 | 84 | 7 / 64 | 4 / 8 |
| Both parallax signal-to-noise ratios ≥ 10 | 73 | 5 / 64 | 2 / 8 |
| Minimum binding mass below 2 solar masses | 75 | 2 / 64 | 2 / 8 |
| All five stricter cuts | 38 | 2 / 64 | 1 / 8 |
| Also require fewer than six other eligible sources within 5 arcmin of each star | 35 | 2 / 64 | 1 / 8 |

Each individual change starts from the same baseline. The period sensitivity test excludes ratios within 1% of j/k with 1 ≤ k ≤ j ≤ 4. Six is the 90th percentile of the eligible-neighbour count. It measures the density of this filtered sample only. The screen misses real systems. ES 1056 and TIC 45523745 lose eligibility under the two-RUWE cut. TIC 89062612 survives.

The original 32 shifts compare ordered lists. For the new local control we took unordered pairs separated by 60–180 arcsec and mapped squared separations linearly onto the squared 0.5–60 arcsec interval. We repeated the astrometric and period filters with those hypothetical distances. The small-angle area ratio is 28,800/3,599.75. This control can include real wide systems and associations. Neither control simulates leakage of nearby light, Gaia source splitting, aliases or correlated survey systematics. They are diagnostics of the excess over comparison fields, not impurity estimates.

[Threshold results](results/sensitivity.csv) · [Per-pair survival](results/survival.csv) · [Local comparison set](results/annulus.csv)

## Catalogue overlap

We queried ESA's [Gaia DR4 resolved pair](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_resolved_pair.html) and supplementary tables by primary ID, including both members of every pair. Three batches per table cover 192 component IDs and five other project targets. Initial service errors were retried. The completed [queries and CSV responses](input/recheck/) give 51 main-table rows and no supplementary rows. Requiring **both** exact IDs in either order yields 48 matches. Of those, 36 have common motion and parallax models, nine common parallax with different motion, two DiverseAcceleration and one DiverseJerk. The latter three label additional motion in the Gaia solution. They do not prove extra stars. The carbon pair was absent from those two resolved-pair tables and remains listed in Islam (2026).

The [Shariat et al. 5 kpc catalogue](https://doi.org/10.5281/zenodo.17957444) matches 59 by the [earlier positional rule](README.md). Twenty-six also match Gaia, giving 81 in the union. Five of the 96 have both exact component IDs in Table 1 of [Fezenko, Hwang and Zakamska (2022)](https://arxiv.org/abs/2202.00021). All five survive the stricter cuts. We also checked that small table by position within three arcseconds at each end. [Matches and misses](results/priorpairs.csv).

### Six of the 35 without a 5 kpc match

| Local row | Earlier evidence and remaining problem |
|---|---|
| 200 | WDS STI 2097 since 1911. Both periods occur in DR3. Distinct clocks are plausible. |
| 204 | CzeV635 / HD 46130. Both Gaia IDs occur in GBMS group 3450408, linked via a third ID with high chance-alignment scores. The fainter signal is much weaker in blue and red than in G. |
| 208 | WDS ES 1861 since 1920. NN Cep is eclipsing. VSX lists the neighbour as RS at 0.120705 days, half the 0.241411-day candidate period. The current data do not resolve that ambiguity. |
| 215 | Gaia ResolvedPairFixed and both DR3 eclipse entries. Little evidence for alternating depths in the first component. |
| 219 | Gaia ResolvedPairFixed and both DR3 eclipse entries. The period-halving test remains ambiguous. |
| 221 | Both already have DR3 eclipse entries. Separate signals are supported by [TESS](../reports/resolved-pairs.md) and cross-band checks. A useful candidate for spectroscopy. |

[Extracted matches within 12 arcsec of component A](input/recheck/historical.csv) and [VizieR requests and input hashes](input/recheck/sources.csv) cover the AAVSO International Variable Star Index, Washington Double Star Catalog and Gaia DR3 eclipse table. We also filtered the [full Gaia GBMS file](https://cdn.gea.esac.esa.int/Gaia/gdr4/Performance_verification/GbmsMultiples/data/GbmsMultiples.parquet), 5,002,654 rows, MD5 6d6a353375b0875c72bd4c1dc82a2f4f. [Group extracts](input/recheck/groups.csv) include all links of groups touching the 197 IDs. [SIMBAD bibliography](../analysis/prior/combined.csv) and [MSC and literature audit](../analysis/prioraudit.csv) provide complementary checks. Catalogue gaps and missing titles do not prove novelty.

### Cross-band tests

The [colour test](../analysis/colourcheck.py) evaluates fixed DR4 eclipse models at G, BP and RP epochs. Fit only intercept and amplitudes while holding out groups separated by gaps over two days. The primary metric is held-out RMS with both templates divided by RMS with the neighbour alone. The second replaces the target shape in the denominator by its average with the half-cycle-shifted shape. A value near one for that comparison gives little evidence for alternating eclipses. For row 221 the BP/RP ratios for adding each source are 0.49/0.33 and 0.62/0.34. For row 208 A they are 0.97/0.94 and the half-period ratios both exceed 1.00. These bands share transits, the underlying periods were already fitted, and nearby windows can overlap. [All bands and controls](../analysis/challenges/colour.csv).

Run `python3 robustness.py` and `python3 priorpairs.py` in survey/. The first uses the eligible Parquet files. The second uses the stored TAP returns, literature table excerpt and output from the first. Run `python3 colourcheck.py` in analysis/ for the last table.
