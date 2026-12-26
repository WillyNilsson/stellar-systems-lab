# An all-sky search for pairs of eclipsing-binary candidates

The tighter screen found **96 pairs of separate Gaia sources with distinct periods**. Fifty-nine match a previous wide-binary catalogue at both positions. The [extended check](follow-up.md) adds 22 Gaia resolved-pair entries and tests a stricter 35-pair subset. Many of the component stars were previously known. Two matching periods can still be aliases, contaminants or stellar variability unrelated to eclipses.

![Projected separations, relative speeds and comparison fields](../figures/sky-search.png)

The [annotated list](results/annotated.csv) includes all 215 broad candidates. Select rows with both `tight` and `distinct` true for the 96. This subset has 192 different source IDs. Row labels in `local_row` identify systems followed up in the [research notebook](../README.md). Local order A/B can be reversed relative to the ascending numerical order here. Keep Gaia identifiers as integers or text. Spreadsheets using floating point for 19-digit identifiers can silently change the last digits.

## What was searched

1. We checked 1,788 [Gaia DR4 eclipse catalogue](https://gaia.aip.de/metadata/gaiadr4/vari_eclipsing_binary/) Parquet shards against their [published checksums](input/ebchecksum). They contained 2,392,500 distinct IDs.
2. We queried all IDs in [133 nonoverlapping blocks](input/batches.csv), uploading signed 64-bit identifiers to GAVO's gaia.dr4lite and ESA's gaiadr4.gaia_source. GAVO handled 1,600,000 requests by ID and ESA handled 792,500. The main catalogue yielded 2,388,020 sources. Some services timed out. A range counted as attempted only after a response passed format, duplicate and membership checks.
3. We requested all 4,480 [missing IDs](input/unmatched.csv) again from ESA. The main table returned a [header and no rows](input/gaia_source.csv). [All-source astrometry](input/all_source_astrometry.csv) recovered every one and flagged each as absent from the main catalogue. We excluded them from the primary analysis. Adding the 1,149 that pass the basic astrometric cut gave [three extra broad pairs](results/supplement.csv) and no additional tight pairs.
4. We required proper motion and a positive parallax greater than three times its formal uncertainty. The main list then contained **939,931** eligible sources. The remaining sources cannot be assessed with this screen. The input is the Gaia eclipse candidate catalogue, so the survey does not cover every binary in the sky.

## Cuts and counterexamples

A spherical neighbour search out to 60 arcsec found pairs at least 0.5 arcsec apart. We used the arithmetic mean parallax in mas for a common distance. Projected AU equals separation in arcseconds times 1,000 divided by that parallax. Projected relative speed in km/s equals 4.74047 times the norm of the proper-motion difference in mas/yr divided by that same parallax. The error scale ve propagates both proper-motion component errors in quadrature. It omits distance uncertainty, covariance, perspective and photocentre shifts. The parallax difference ds is in combined formal standard errors. These are exploratory filters.

| Filter | Conditions | Observed | Mean displaced count per sky |
|---|---|---:|---:|
| Broad | At most 40,000 projected AU, ds ≤ 4, motion difference below 50% of the smaller motion, projected speed below escape for six solar masses plus 1.5 ve | 215 | 24.672 |
| Tight | Broad plus under 20,000 AU, ds ≤ 3, both parallax signal-to-noise ratios ≥ 5, motion difference below 25%, speed below escape for five solar masses, ve < 2 km/s, maximum available RUWE < 1.6 | 99 | 0.125 |
| Tight with distinct periods | Tight plus period ratio above 1.01 and more than 1% away from 2 | 96 | 0.125 |
| Additional shortlist | Broad with distinct periods, parallax signal-to-noise above 20, 2–30 arcsec, ds < 3, motion difference below 20%, speed < 1 km/s, minimum binding mass < 2 solar masses | 37 | 0.0625 |

The last row is a separate filter, labelled `close` in the data. Its overlap with the 96 is 34. Its size happens to equal the number of tight distinct pairs without a 5 kpc match. They are different subsets. For RUWE the larger finite value is used, or the only finite one. A pair with neither value fails that cut. The binding threshold in solar masses is v² × AU / 42.121². Satisfying it cannot prove the true three-dimensional speed is below escape.

**Controls.** We displaced one copy of the input positions by each of 180, 300, 480, 720, 900, 1,200, 1,500 and 1,800 arcsec along bearings 0°, 45°, 90° and 135°. Positions moved while the measured properties stayed fixed. The [32 controls](results/counts.csv) contain 1,579 broad matches and eight tight matches with distinct periods. The real search counts unordered pairs. Two copies give two possible orders, so we divide total control counts by 64 to put them on the same scale. The full [control pairs](results/control-pairs.csv) are retained.

The comparison tests unrelated projections at roughly similar local densities. It can miss clustered populations, image blends, copied variability and survey systematics on very small scales. The displaced catalogues reuse the same stars. Dividing 0.125 by 96 would not give a calibrated probability for any individual system.

## Is anything new?

The [5 kpc catalogue](https://zenodo.org/records/17957444) and [Gaia multiple groups](https://gaia.aip.de/metadata/gaiadr4/gbms_multiples/) supplied an initial list using [exact IDs](input/Wpairs.csv) and [group members](input/Gpairs.csv). In the 215 real sky pairs, 75 have exact matches in the former and one in the latter. The [position check](results/widepos.csv) propagated both DR4 positions to 2016, searched within 0.8 arcsec of each and recovered one more 5 kpc pair whose second ID changed. The 5 kpc match concerns the wide pair. Whether someone connected both inner periods to those stars is a separate historical question.

Two cautionary examples are row 214, CzeV 2708, in [Zasche et al.](https://arxiv.org/abs/2205.03934), and row 220, ASASSN-V J164351.65−451529.1, in [SkyDex's recorded results](https://github.com/macrogrants/skydex/blob/main/findings/code/gaia-dr4-blended-2plus2-check/verdicts.csv). An absent 5 kpc match does not imply a discovery.

## Reproduce

From this directory, with dependencies from [the analysis requirements](../analysis/requirements.txt), run the following offline.

```sh
python3 verify.py
python3 screen.py
python3 verify.py --rerun
python3 skyfig.py
```

The four Parquet parts store the necessary columns of all eligible sources. They preserve the original numeric precision. The replay writes into rerun/ and checks observed and control pairs against the saved results. The figure reads the supplied annotations. A fresh copy of the [larger source files](input/manifest.csv) is optional. Run `python3 rebuild.py --download-wide` to fetch the 524 MB wide catalogue and crossmatch again. Run `python3 rebuild.py --download-all` to retrieve the eclipse shards and repeat the astrometric join using ESA alone. This is a large network job. Archives can throttle requests and the reconstruction can differ slightly from the original mixed-service CSV precision. The offline replay is the tested reference.

Data credit goes to ESA/Gaia/DPAC, GAVO and Shariat et al. Please follow the [Gaia acknowledgement guidance](https://www.cosmos.esa.int/web/gaia/credits) when publishing work based on these data.
