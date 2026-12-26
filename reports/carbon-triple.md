# The original carbon candidate and its neighbour

## Correction

The pair **Gaia 5746989086150710656 and 5746989086150707200** is already in [Gaia DR4 GBMS](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_performance_verification/ssec_dm_gbms_multiples.html). The [extracted rows](../analysis/gbmsMatches.csv) include both exact IDs in group 3118951 with R = 0.0014725663. That finding supersedes the earlier suggestion of a previously uncatalogued wide companion. The lack of a match in the 5 kpc catalogue did not exclude other catalogues.

The third catalogue source in that group, 5746941704070902400, is a different object from the unseen companion in the 485-day orbit. Its R is about 0.98 and its parallax is about 2.57 mas versus 3.19 for the bright star. Treat it as a likely line-of-sight interloper.

## What survives

The first 50 of 67 usable Gaia visits yield an orbit near 484 days. Holding that fit fixed predicts the last 17 to 0.142 mas RMS versus 1.557 mas for a five-parameter model. A full refit gives 484.54 days. Leaving out one two-day group at a time gives 484.27 to 484.81 days. [Calculation log](../data/results/refitlog.txt) · [Published orbit](https://gams-triage.org/object/5746989086150710656/).

At about 12.36 arcseconds, the wide neighbour is approximately 3,870 AU away in projection. Parallaxes and velocities across the sky are consistent with association. A common systemic radial velocity has not been measured. A **likely triple** is reasonable if the wide association is real. A white dwarf in the short orbit fits the mass estimate under the dark-companion assumption. Its identity is unconfirmed.

## Is the brighter star carbon rich?

In [Roulston et al. table 2](https://content.cld.iop.org/journals/0004-637X/982/2/184/revision1/apjadba53t2_mrt.txt), the visual score is 9, meaning no FAST observation. The scores of 1.000 and 0.60 come from two classifiers. They are model outputs.

For an additional consistency check we took all 109 FAST carbon stars in the broader selection and 109 randomly selected FAST negatives, seed 741. We calibrated the Gaia DR3 XP spectra and compared their shapes after smoothing and dividing out a broad local continuum. Each labelled source was classified in turn with itself and the unlabelled target excluded from the reference set. The control sample is balanced by design.

| Test with 15 neighbours | Carbon among the target's 15 | Correct out of 218 | False positives among 109 negatives |
|---|---:|---:|---:|
| Full spectral shape | 13 | 193 | 20 |
| Blue region | 13 | 189 | 16 |
| Red region | 14 | 170 | 41 |
| Eight broad band contrasts | 14 | 192 | 19 |
| BP−RP colour alone | 15 | 156 | 28 |

The overall accuracy hides an important selection effect. Within ±0.20 mag of this target's BP−RP, **42 of the 44 reference stars already have a positive FAST label**. Restricting the spectral comparison to these sources gives 14 positives in 15 neighbours. That adds little at the target's specific colour. The earlier probability scores and this test also draw on the same Gaia spectra. The [RVS line test](original-RVS.md) recovers the catalogue velocity but does not confirm the chemistry.

The source is a credible carbon-dwarf candidate. A claim of independent spectroscopic confirmation should use [the other system with a published FAST classification](carbon-pair.md).

[Detailed comparison](../analysis/xp/tests.csv) · [Colour restrictions](../analysis/xp/colour.csv) · [Nearest spectra](../analysis/xp/neighbors.csv)
