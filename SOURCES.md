# Survey and literature index

* [ESA Gaia archive](https://gea.esac.esa.int/archive/) and [Gaia DR4 documentation](https://gea.esac.esa.int/archive/documentation/GDR4/) supply astrometry, photometry, spectroscopy and published models. Credit ESA and the Gaia Data Processing and Analysis Consortium.
* [Gaia two-body orbit definitions](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_two_body_orbit.html), [GBMS group definitions](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_performance_verification/ssec_dm_gbms_multiples.html) and [epoch spectra](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_epoch_spectrum.html)
* [GAVO TAP](https://dc.g-vo.org/tap), [CDS VizieR](https://vizier.cds.unistra.fr/) and [SIMBAD](https://simbad.cds.unistra.fr/) supply cross-checks.
* [NASA TESS at MAST](https://archive.stsci.edu/missions-and-data/tess) and [TESScut](https://mast.stsci.edu/tesscut/) supply calibrated image time series. [ZTF at IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html) supplies ground-based photometry.
* [Shariat et al. wide pairs to 5 kpc](https://zenodo.org/records/17957444), [El-Badry et al. wide binaries](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/506/2269), [Multiple Star Catalog](https://www.ctio.noirlab.edu/~atokovin/stars/), [Roulston et al. carbon candidates](https://doi.org/10.3847/1538-4357/adba53)
* [GAMS ES 1056 component](https://gams-triage.org/object/406105650514254080/), [GAMS TIC 45523745](https://gams-triage.org/object/5316825163457537024/), [GAMS carbon candidate](https://gams-triage.org/object/5746989086150710656/), [GAMS original target](https://gams-triage.org/object/987859623590422784/)

The named projects produced the observations. They have not endorsed the interpretations here. Consult each archive's terms and acknowledgement instructions for use in publications.

## Carbon and DESI sources

The [FAST score definitions and source rows](https://content.cld.iop.org/journals/0004-637X/982/2/184/revision1/apjadba53t2_mrt.txt) are from Roulston et al. (2025). [DESI DR1](https://data.desi.lbl.gov/doc/releases/dr1/) and the [Milky Way Survey stellar-parameter catalogue](https://data.desi.lbl.gov/doc/releases/dr1/vac/mws/) provide spectroscopy of the neighbouring K star. See [DESI acknowledgments](https://www.desi.lbl.gov/acknowledgments/) for attribution and collaboration credits. Credit ESA/Gaia/DPAC and [GaiaXPy](https://gaiaxpy.readthedocs.io/) for the XP spectra and calibration.

## Eclipse checks and earlier work

[ZTF catalogue](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/249/18), [ATLAS](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/AJ/156/241), [Gaia-ESO](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/608/A95), [SPYGLASS](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJ/917/23), [VSX](https://www.aavso.org/vsx/), the [Washington Double Star Catalog](https://www.astro.gsu.edu/wds/) and [Multiple Star Catalog snapshot](https://www.ctio.noirlab.edu/~atokovin/stars/newmsc-20260619.tar.gz) provide earlier identifications.

The text searches span [Fezenko et al.](https://arxiv.org/abs/2202.00021), the TESS studies at [2202.05790](https://arxiv.org/abs/2202.05790), [2309.14200](https://arxiv.org/abs/2309.14200), [2510.27470](https://arxiv.org/abs/2510.27470), [2608.22935](https://arxiv.org/abs/2608.22935), [Zasche et al.](https://arxiv.org/abs/2205.03934) and the [SkyDex comparison](https://github.com/macrogrants/skydex/tree/main/findings/code/gaia-dr4-blended-2plus2-check). The [archived SIMBAD results](analysis/prior/combined.csv) came from the Harvard mirror via queued TAP. They also include nearby objects. Match by coordinates before attributing a paper to a source.

## ESO and Gaia-ESO spectra

Based on observations collected at the European Southern Observatory under ESO programme 188.B-3002(J), retrieved from the [ESO Science Archive Facility](https://archive.eso.org/). Credit also goes to the Gaia-ESO Survey and its reductions, described in the [ESO data release](https://www.eso.org/rm/api/v1/public/releaseDescriptions/152). Use the [raw observation manifest](data/giraffe-raw.csv), [alternate reductions](analysis/eso/spectra.csv), [Merle et al. candidate table](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/608/A95) and [Gaia-ESO velocity catalogue](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A+A/676/A129) for the spectroscopy of TIC 89062612 and its comparisons.

## Astrometric quadruple catalogue

The [row 591 excerpt](analysis/prior/islam591.csv) is from Md Rashadul Islam (2026), [Wide pairs of astrometric binaries in Gaia DR4, version 2](https://doi.org/10.5281/zenodo.25563402), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [preprint](https://arxiv.org/abs/2612.21015) describes the cuts. The extracted row retains the published values. The cross-match to Roulston et al. is our calculation.

## Earlier time series

[NASA Exoplanet Archive / SuperWASP DR1](https://exoplanetarchive.ipac.caltech.edu/docs/SuperWASPMission.html) provides both time series and their [processing notes](https://exoplanetarchive.ipac.caltech.edu/docs/SuperWASPProcessing.html). The [reanalysis](reports/superwasp.md) links to the original tables.

## Carbon pair, ultraviolet checks and Roman spectra

* The [stellar sequence](https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt) and [2MASS measurements](analysis/q/carbon1tmass) are documented in the [mass calculation](reports/carbon-mass.md).
* MAST provides [two WFI14 files](data/roman-raw.csv) from programme 1022. [Roman extraction](reports/roman.md) gives detector geometry and caveats. Technical curves from NASA's [Roman technical information](https://github.com/RomanSpaceTelescope/roman-technical-information) include field-centre dispersion, WFI14 edge wavelengths and effective area, released under [CC0](analysis/roman/NASA-CC0.txt).

## Observing programmes and rights

This work uses data from the European Space Agency mission [Gaia](https://www.cosmos.esa.int/gaia), processed by the [Gaia Data Processing and Analysis Consortium](https://www.cosmos.esa.int/web/gaia/dpac/consortium). The national institutions participating in the Gaia Multilateral Agreement funded DPAC. Based on observations collected at the European Southern Observatory under ESO programme 188.B-3002(J) and data obtained from the ESO Science Archive Facility. The VLT measurements use detector strips and spectra from the Gaia-ESO survey. The NASA missions TESS and the Nancy Grace Roman Space Telescope provided observations obtained at [MAST](https://archive.stsci.edu/publishing/data-use), operated by STScI for NASA. Roman programme 1022 is commissioning material.

The [DESI Collaboration et al. (2026), AJ 171, 285](https://ui.adsabs.harvard.edu/abs/2026AJ....171..285D/abstract) DR1 products are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The repository includes catalogue subsets and spectral extracts converted from the archive files. The [DESI project credit](data/DESI-acknowledgments.txt) accompanies those files in accordance with its [instructions](https://data.desi.lbl.gov/doc/acknowledgments/). For reuse follow the applicable archive terms and cite the originating authors of any input catalogue. The project's own license does not replace these terms.

## Resolved pairs and comparison fields

The [ESA main table](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_resolved_pair.html) and [supplement](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_resolved_pair_supp.html) were queried at the [ESA TAP endpoint](https://gea.esac.esa.int/tap-server/tap/sync) in CSV format. The six successful queries and responses are under [survey/input/recheck](survey/input/recheck/). Fezenko, Hwang and Zakamska (2022), [Enhancement of Double-Close-Binary Quadruples](https://arxiv.org/abs/2202.00021), Table 1 supplied the sixteen IDs and positions used here. Credit USNO's Washington Double Star Catalog, the AAVSO International Variable Star Index, Gaia DR3 and the CDS VizieR service for the cross-identifications in the [historical extracts](survey/input/recheck/historical.csv).
