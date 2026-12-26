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


## The first five systems

The table below gives the earlier, narrower search for distant companions. The El-Badry column applies to that one catalogue alone. The negative entry for 5746989086150710656 is superseded for prior work by the positive Gaia GBMS match above. See also the [broader carbon search](carbon-pair.md).

I used Roulston et al. table 2, requiring dereddened absolute G > 5 and parallax > 0.8 mas and > 5 times its uncertainty. These are exploratory cuts. I retained candidates regardless of carbon confidence. The 1,067 targets had 15,858 neighbour comparisons within 54 arcsec in Gaia DR3 with parallax > 0.3 mas. A loose cut used separations > 0.5 arcsec, parallax agreement within 4 combined errors and proper-motion difference < 4 mas/yr. I narrowed this to 23 comparisons requiring neighbour parallax signal-to-noise > 5, agreement within 3 errors, differential tangential speed < 2 km/s, primary motion > 5 mas/yr and projected separation < 15,000 AU. Five primary IDs returned Gaia DR3 orbital solutions. I then used the DR4 orbital astrometry for the primaries. These selections favour detectable systems. The counts do not estimate occurrence rates.

| Inner Gaia ID | Outer Gaia ID | DR4 days | Projected AU | In El-Badry 2021 |
|---|---|---:|---:|---|
| 4212627137946990336 | 4212627137948414592 | 606.03 | 524 | Yes |
| 6784523000111321216 | 6784523000111320960 | 232.32 | 1,535 | Yes |
| 5746989086150710656 | 5746989086150707200 | 484.61 | 3,873 | No |
| 4702658652733256832 | 4702658652733257600 | 729.01 | 6,288 | Yes |
| 570838988008198912 | 570838983711761152 | 923.61 | 2,099 | Yes |

The system beginning 67845 is explicitly in [a published high-multiplicity table](https://pure.uva.nl/ws/files/217819463/A_Deficit_of_Massive_White_Dwarfs_in_Gaia_Astrometric_Binaries.pdf#page=12). The system beginning 42126 changed significantly from about 719 days in DR3 to 606 in DR4. The other pair listings establish previous wide-pair records. Further research would be needed to know whether the triple interpretations are new.
