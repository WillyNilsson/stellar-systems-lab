# Can we put each eclipse signal on the right star?

**Yes, most convincingly for TIC 89062612 / 89062610 and STI 2097.** Each field contains two sources with distinct periodic variability. The first pair has particularly consistent sky motion across Gaia releases. STI 2097 has particularly strong evidence for unequal alternating minima. Two separate binaries are plausible in each field. Binding each pair of binaries into one gravitational system is a further inference.

![ZTF observations compared with fixed Gaia eclipse templates](../figures/resolved-pairs.png)

## Ground-based observations and a swap test

We searched the full [ZTF light curves](https://irsa.ipac.caltech.edu/Missions/ztf.html) without supplying the period. For both stars in each of the four rows below, the strongest sinusoidal peak over 0.1–12 cycles per day falls within 0.1 inverse observing spans of twice the Gaia orbital frequency. A binary can produce two dips in one orbit. This test alone leaves a factor-of-two ambiguity.

Then we predicted the measurements from 2023 onward using the [Gaia DR4 eclipse models](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_eb/ssec_cu7var_eb_intro.html). The table shows Pearson correlations with each star's own template and with the neighbour's template substituted at precisely the same times. The Gaia period, epoch and shape were fixed. A and B here follow the [local source order](../analysis/names.csv), which can differ from historical double-star labels.

| Pair and local row | Gaia periods in days, A / B | ZTF points A / B | Own model A / B | Swapped A / B |
|---|---|---|---|---|
| TIC 89062612 / 89062610 · 105 | 0.326616 / 1.202148 | 84 / 83 | .900 / .935 | .045 / .058 |
| STI 2097 · 200 | 0.588862 / 0.626861 | 109 / 113 | .921 / .983 | .193 / .156 |
| TIC 27699170 / 27699167 · 210 | 1.018760 / 0.619613 | 249 / 249 | .911 / .830 | .051 / −.001 |
| TIC 131157187 / 131157167 · 212 | 0.248025 / 0.352497 | 496 / 496 | .960 / .930 | −.087 / −.192 |

The correlations use the largest homogeneous ZTF object series in the interval. We selected these examples after inspecting the data. A split by date tests prediction with the external model, but cannot estimate a discovery false-alarm rate. Resampling whole observing nights 1,200 times gave a positive 2.5th percentile for the advantage of the correct template in all eight series. The blind search combines filters after removing each object's median. The best frequency in the later subset alone for row 105 B is the fourth harmonic, with the twice-per-orbit peak ranked fifth. The figure fits only a display scale and baseline.

## Which pairs hold up?

**Row 105.** The sources are 5.008 arcsec apart, about 1,084 projected AU. Their parallax difference is 0.71 combined standard errors. The transverse velocity difference changed only from 0.81 to 0.88 km/s between Gaia DR3 and DR4. The [5 kpc wide-pair catalogue](https://zenodo.org/records/17957444) already links them, with a reported chance-alignment ratio of 0.000013. That ratio concerns the wide association. Both stars are also in [SPYGLASS I](../analysis/cand/spyglass105) and were already known as variable stars.

The [Gaia-ESO table](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J%2FA%2BA%2F608%2FA95&-c=54.576899184534064%20-27.37598107313142&-c.rs=20&-out.all) lists double-lined candidate 03381845−2722333 near A with velocities −46.86 and +98.89 km/s at MJD 56208.238. These are two components in a single observation. Their average need not be the systemic velocity. The [follow-up analysis of the four original VLT exposures](VLT-105.md) found the correct fibre and recovered two moving sets of lines. The raw targeting magnitude has a blank passband. Gaia lists −84.69 ± 8.03 km/s for B with an outlier probability of 0.83. It rejects the nominal single-source value for A. This is a material obstacle to demonstrating common systemic motion.

**Row 200.** [WDS STI 2097](../analysis/cand/wds200) has observations dating to 1911. Both periods occur in the [2020 ZTF table](../analysis/cand/ztfcat200). At 6.38 arcsec or about 8,046 projected AU, the pair's relative motion dropped from 0.98 to 0.37 km/s between releases. The parallax tension fell from 3.19 to 1.37 combined standard errors. A has a smooth light curve and Gaia's physical eclipse model gives an inclination near 45 degrees. Ellipsoidal distortion could contribute much of the signal. The measurements establish two periods more firmly than the eclipse geometry of A.

**Row 210.** The first source repeats every 0.50938 days in ZTF. Gaia doubles this to 1.01876 days. The two values predict the later ZTF data comparably well. TESS gives a small, repeatable preference for alternating minima. The second source has a much clearer answer. A periodic fit trained on pre-2023 ZTF observations near 0.61961 days predicts later g and r data with correlations .933 and .934. Starting near the former [Gaia DR3 period](../analysis/cand/gaia3210) of 0.34979 days yields .022 and .047. An [earlier ATLAS entry](../analysis/cand/atlas210) already has 0.619506 days. DR3 implied a projected relative speed of 1.41 km/s, which would require at least 7.84 solar masses for binding at the projected separation. DR4 gives 0.54 km/s and a minimum of 1.17 solar masses. Treat this association cautiously.

**Row 212.** The newer ID 4309023697482119296 corresponds to DR3 4309023697476692992. Both ends of the pair match the [earlier wide-binary table](../analysis/cand/eb212) and the [5 kpc catalogue](https://zenodo.org/records/17957444). Both are ZTF variables. This is a useful check on a method that otherwise mistakes changed identifiers for new objects. The precise full period of A needs care because the two minima are similar.

## Image and period checks

In each [TESS cutout](../data/tess-sources.csv) we fitted both Gaia light curves simultaneously to each filtered pixel. We fitted an approximate point-spread function to each variability image and compared the vector joining the two fitted positions with the vector predicted by Gaia. For row 105 the discrepancies in five sectors are under 0.09 TESS pixel. For STI 2097 all four are under 0.04 pixel. These are subpixel estimates in a broad, blended image. ZTF provides a separate spatial check. The [sector table](../analysis/tresults.csv) reports weak and reversed signals too.

A second test splits each predicted flux curve into a part repeating every half period and a part changing sign each half period. In STI 2097 the changing part improves prediction in the second half of all four sectors for both stars. For row 105 B it improves all five sectors, even though a flexible ZTF fit alone can favor half the period. For row 105 A it is weak. The [day-grouped error estimates](../analysis/oddcheck.csv) are diagnostics. Their interpretation depends on the template, phasing, instrumental trends and spot activity.

**Failures retained.** In row 94 the first source fails the blind full-series frequency test. Rows 203 and 217 have weak ground-based evidence for A. Row 216 has two strong ZTF signals but a TESS position mismatch of 0.23–0.25 pixel, comparable to the separation. Row 214 is CzeV 2708, already in [Zasche et al. (2022)](https://arxiv.org/abs/2205.03934). Row 206 matches [Fezenko et al. (2022)](https://arxiv.org/abs/2202.00021). These checks rule out treating the sample as a list of new discoveries.

## Three additional fields from the complete survey

We tested nine further [TESS cutouts](../data/tess-sources.csv). The following are diagnostic checks. They use the periods listed by Gaia DR4. The reported position error is the discrepancy in the vector connecting the two variable images, measured in TESS pixels.

| Row and TIC numbers | Periods in days | Sectors | Vector discrepancy | Assessment |
|---|---|---|---|---|
| 220 · 234747500 and 234742498 | 3.53572, 2.19674 | 12, 66, 103 | 0.015–0.054 | Clear signals in blended pixels. Both components had already been studied together by SkyDex. |
| 221 · 224564161 and 224555455 | 0.87867, 0.78077 | 12, 66, 103 | 0.020–0.054 | Alternating minima are recovered for both periods. Both had earlier Gaia eclipse entries. |
| 222 · 1213367889 and 343469304 | 0.26746, 0.65944 | 12, 93, 103 | 0.014–0.049 | Clear second period, much weaker first signal, separation only 0.11–0.12 pixel. |

The strongest of the three is ASASSN-V J164351.65−451529.1, row 220. The older DR3 listing gave A about 9.02 days. [SkyDex's component list](https://github.com/macrogrants/skydex/blob/main/findings/code/gaia-dr4-blended-2plus2-check/stars.csv) gives both exact DR4 identifiers. See also their [conclusions](https://github.com/macrogrants/skydex/blob/main/findings/code/gaia-dr4-blended-2plus2-check/verdicts.csv). Our TESS template correlations are 0.95–0.97 for A and 0.81–0.88 for B. In 11 valid Gaia velocity visits to B, leave-group-out errors fell from 102 to 90 km/s. Swapping the periods gave 92 km/s. Those errors are too similar and too large for a useful velocity confirmation. The other five stars in these three fields had no valid single-line velocities in the retrieved epoch tables.

Full [pixel fits](../analysis/tresults.csv), [odd-even tests](../analysis/oddcheck.csv) and [velocity results](../data/results/velocity-pairs.txt) include these cases. Some sky input tables for rows 217–222 are two-target extracts used for geometry. They do not measure the completeness of the surrounding field. The queued Harvard SIMBAD bibliography below predates rows 220–222. Follow-up queries to Harvard, Strasbourg and the South African mirror failed or timed out. Treat the bibliography for these three pairs as incomplete.

## Reproduce

From the analysis directory run `python3 periods.py`, `python3 aliases.py`, `python3 oddcheck.py`, `python3 releasecheck.py` and `python3 groundfig.py`. [The release comparison](../analysis/releases.csv) propagates DR4 positions to 2016, uses one common distance for the proper-motion difference and ignores covariance, perspective and internal photocentre shifts. The two Gaia releases share observations. The estimated lower mass is the escape-speed threshold using projected quantities. It cannot demonstrate binding.

The [SIMBAD bibliography](../analysis/prior/combined.csv) came from a queued query at the Harvard mirror. The [prior-work screen](../analysis/prioraudit.csv) also checks the June 2026 Multiple Star Catalog and exact numeric tokens in selected papers and SkyDex. Its TIC fields use exact historical identifier matches. The positional checks in names.csv supersede missing TIC fields there. Small TIC identifiers, aliases, supplementary tables, other catalogues and unindexed publications can escape text searches. No priority claim is made.
