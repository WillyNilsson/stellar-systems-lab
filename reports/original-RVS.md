# What the newly retrieved spectra add

**Gaia 987859623590422784** has 32 [Gaia DR4 RVS epoch spectra](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&ID=987859623590422784&RELEASE=Gaia+DR4&FORMAT=CSV&DATA_STRUCTURE=DATAMODEL_GAIA&USE_ZIP=true). The [epoch velocity table](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE&ID=987859623590422784&RELEASE=Gaia+DR4&FORMAT=CSV&DATA_STRUCTURE=DATAMODEL_GAIA&USE_ZIP=true) has no usable individual velocity measurements. The [archive documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_epoch_spectrum.html) gives the wavelength grid, normalization and reference frame. All spectra were identified by their source IDs.

## What was tested

We searched for absorption around the three prominent calcium lines with vacuum rest wavelengths 850.035, 854.444 and 866.452 nm ([RVS photometry paper](https://discovery.ucl.ac.uk/id/eprint/10150688/2/Seabroke_Gaia%20Data%20Release%203_AAM2.pdf)). Each epoch gets inverse-variance weight based on its median reported uncertainty. A narrow Gaussian with velocity width 22 km/s and a broad 270 km/s Gaussian of equal area suppress the local continuum. We scan a constant velocity from −500 to +500 km/s in 2 km/s steps, alone and with either sign of the motion from the earlier joint orbit. This is a simple line search. The normalized fluxes and interpolation errors may be correlated.

To estimate how easily fluctuations can imitate a result, we randomly change the sign of each epoch's contributions as a group and repeat the entire search. Seed 8552 gives 4,096 randomized maxima. This preserves within-epoch correlations and assumes approximately symmetric noise. It is an empirical diagnostic, with no calibrated false-alarm probability.

| Object | Visits | Approximate combined signal/noise per sample | Best constant shift | Random maxima at least as large as observed |
|---|---:|---:|---:|---:|
| Original red star | 32 | 1.17 | Unreliable | 2,401 / 4,096 |
| Separate carbon candidate 5746989086150710656 | 32 | 4.17 | +76 km/s | 0 / 4,096 |

The first result leaves the orbit and companion mass essentially unchanged. The second agrees with Gaia's own aggregate value of +76.6 ± 4.6 km/s using overlapping data. It does not choose the sign of that orbit or establish carbon chemistry. The RVS band omits the main optical and near-infrared ZrO regions discussed in the [original analysis](Findings.md).

## Reproduce

From the repository's analysis directory run `python3 spectest.py`. The joint orbit in `rv/redjoint.csv` comes from `original/validation.py`. Run `python3 derive_redorbit.py` to recreate it. Full outputs are in [the saved test log](../data/results/spectestlog.txt). Columns labeled plus and minus allow for the sky orbit's line-of-sight sign ambiguity.
