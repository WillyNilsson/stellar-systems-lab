# Searches around Gaia 987859623590422784

These observations concern the original red star only. The [red-star review](Findings.md) discusses astrometry and infrared light. The [later RVS test](original-RVS.md) records the low signal in the Gaia spectrometer. The [returned MAST field list](../analysis/original/MASTcone.json) is also included. Empty archive responses concern only the specified search. An outage, timeout or absent exposure places no physical constraint.

## Archival checks

* MAST returned all 14 records within 5.04 arcsec, all imaging. Five PS1, four TESS, three TICA and two GALEX. No HST or JWST. A separate HST/HLA/JWST centre search returned zero with OK status, and a control field returned 30.
* **GALEX covered the star.** Field AIS_75_1_82, MAST observation 14675. The nearest revised AIS catalogue entry is 0.6453 arcmin away. I projected the star onto both FITS exposure maps and count images. The 6 arcsec aperture includes 48 pixels. Local backgrounds use a 20–70 arcsec annulus. At 9 arcsec I get 53 versus 53.7 expected near-UV counts and 9 versus 7.0 far-UV counts.

| Band | Exposure map | Counts within 6″ | Expected background | Poisson upper tail | Approximate 95% aperture limit, AB |
|---|---:|---:|---:|---:|---:|
|NUV|196.6 s|27|22.82|0.216|22.72|
|FUV|216.3 s|6|2.98|0.082|22.13|

Neither is convincing. Limits use the one-sided Poisson upper bound on total counts minus estimated background, divided by mean effective response (163.55 and 187.42 s), with [GALEX zero points](https://asd.gsfc.nasa.gov/archive/galex/Documents/GALEX%20GI%20CYCLE4_files/APJS-12-07.pdf). They neglect aperture losses, background uncertainty, extinction and calibration systematics. Do not use these as total-flux limits or firm white dwarf temperatures.

* Swift 07021783001 was 14.33 arcmin away with 82.7 s in XRT photon-counting mode. The [exposure map](https://nasa-heasarc.s3.amazonaws.com/swift/data/obs/2019_10/07021783001/xrt/products/sw07021783001xpc_ex.img.gz) gives zero at the star. XMM and Chandra master tables returned no centres within 18 arcmin. No new X-ray constraint. The German eROSITA footprint caveat in the supplied report still applies.
* Keck DEIMOS, ESI, HIRES, KCWI, MOSFIRE, NIRES, NIRSPEC, LRIS and OSIRIS returned headers only in a roughly 21 × 21 arcmin box. Gemini returned an empty list within 300 arcsec and unrelated observations at 1800 arcsec. The Nordic Optical Telescope returned “No data found” within 6 arcmin for ALFOSC, FIES and NOTCam. ESO returned no overlapping records. CADC returned CFHT, VLASS and IRIS imaging after excluding APASS and TESS. Pointing searches can miss offset slits, masks or incomplete metadata.
* The Legacy viewer's DESI DR1 layer returned two distant galaxies and no target match. The VizieR mirror returned no VSX entry within 5 arcsec. Direct VSX was blocked. The [CDS outage notice](https://cds.unistra.fr/) explains the failure of Strasbourg SIMBAD and VizieR. Harvard SIMBAD initially timed out. The [later queued Harvard request](../analysis/prior/combined.csv) succeeded across the comparison fields with no entry in the six-arcsecond search around this star. ESA reported an anonymous queue limit. NOIRLab and GTC did not yield valid target results. The DR2 viewer request returned HTML. ING, CAHA, MMT, LBT, UKIRT, a full IRSA image search and later survey releases remain unverified. Earlier nulls outside the checks above were not independently validated.

## Direct queries and files

The Nordic Optical Telescope links open the forms. Some links return raw tables or compressed FITS files.

* [gamsobj](https://gams-triage.org/object/987859623590422784/)
* [full](https://tap.gams-triage.org/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+%2A+FROM+gams_dr4.catalog_default+WHERE+source_id%3D987859623590422784)
* [VizUS](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-c=106.181004%20%2B54.713402&-c.rs=5&-out.max=5&-source=II/246/out,B/vsx/vsx,I/355/gaiadr3,V/164/dr5)
* [vizspec](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-c=106.181004%20%2B54.713402&-c.rs=5&-out.max=5&-source=V/164/dr5,V/156/dr7med,V/154/sdss16,II/328/allwise,B/vsx/vsx,I/355/gaiadr3)
* [vizmore](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-c=106.181004%20%2B54.713402&-c.rs=10&-out.max=10&-source=II/328/allwise,II/363/unwise,II/379/smssdr4,II/375/galex,II/349/ps1,II/364/virac,II/319/las9,II/310/ukidss,II/365/catwise,II/366/catalog,II/246/out)
* [MASTcone](https://mast.stsci.edu/api/v0/invoke?request=%7B%22service%22%3A+%22Mast.Caom.Cone%22%2C+%22params%22%3A+%7B%22ra%22%3A+106.181004%2C+%22dec%22%3A+54.713402%2C+%22radius%22%3A+0.0014%7D%2C+%22format%22%3A+%22json%22%2C+%22pagesize%22%3A+500%2C+%22page%22%3A+1%7D)
* [hst](https://mast.stsci.edu/vo-tap/api/v0.1/caom/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=votable&QUERY=SELECT+TOP+30+obs_collection%2Cinstrument_name%2Cobs_id+FROM+ivoa.obscore+WHERE+obs_collection+IN+%28%27HST%27%2C%27JWST%27%2C%27HLA%27%29+and+s_ra+between+105.88+and+106.48+and+s_dec+between+54.54+and+54.89)
* [ctrl](https://mast.stsci.edu/vo-tap/api/v0.1/caom/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=votable&QUERY=SELECT+TOP+30+obs_collection%2Cinstrument_name%2Cobs_id+FROM+ivoa.obscore+WHERE+obs_collection+IN+%28%27HST%27%2C%27JWST%27%2C%27HLA%27%29+and+s_ra+between+83.8+and+83.83+and+s_dec+between+-5.42+and+-5.36)
* [galexcat](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-c=106.181004%20%2B54.713402&-c.rm=35&-sort=_r&-out.add=_r&-out.max=5&-source=II/335/galex_ais,II/312/ais,II/379/galex_ais)
* [galexmast](https://mast.stsci.edu/api/v0/invoke?request=%7B%22service%22%3A+%22Mast.Caom.Products%22%2C+%22params%22%3A+%7B%22obsid%22%3A+%2214675%22%7D%2C+%22format%22%3A+%22json%22%2C+%22pagesize%22%3A+500%2C+%22page%22%3A+1%7D)
* [nd-exp](https://galex.stsci.edu/data/GR6/pipe/02-vsn/50075-AIS_75/d/01-main/0001-img/07-try/AIS_75_sg82-nd-exp.fits.gz)
* [fd-exp](https://galex.stsci.edu/data/GR6/pipe/02-vsn/50075-AIS_75/d/01-main/0001-img/07-try/AIS_75_sg82-fd-exp.fits.gz)
* [nd-cnt](https://galex.stsci.edu/data/GR6/pipe/02-vsn/50075-AIS_75/d/01-main/0001-img/07-try/AIS_75_sg82-nd-cnt.fits.gz)
* [fd-cnt](https://galex.stsci.edu/data/GR6/pipe/02-vsn/50075-AIS_75/d/01-main/0001-img/07-try/AIS_75_sg82-fd-cnt.fits.gz)
* [nd-rrhr](https://galex.stsci.edu/data/GR6/pipe/02-vsn/50075-AIS_75/d/01-main/0001-img/07-try/AIS_75_sg82-nd-rrhr.fits.gz)
* [fd-rrhr](https://galex.stsci.edu/data/GR6/pipe/02-vsn/50075-AIS_75/d/01-main/0001-img/07-try/AIS_75_sg82-fd-rrhr.fits.gz)
* [heasarc](https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=votable&QUERY=select+top+20+ra%2Cdec%2Cobsid+from+swiftmastr+where+contains%28point%28%27ICRS%27%2Cra%2Cdec%29%2CCIRCLE%28%27ICRS%27%2C106.181004%2C54.713402%2C0.3%29%29%3D1)
* [swiftobs2](https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=votable&QUERY=select+%2A+from+swiftmastr+where+obsid%3D%2707021783001%27)
* [exposure](https://nasa-heasarc.s3.amazonaws.com/swift/data/obs/2019_10/07021783001/xrt/products/sw07021783001xpc_ex.img.gz)
* [xmm2](https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=votable&QUERY=select+ra%2Cdec%2Cobsid+from+xmmmaster+where+contains%28point%28%27ICRS%27%2Cra%2Cdec%29%2CCIRCLE%28%27ICRS%27%2C106.181004%2C54.713402%2C0.3%29%29%3D1)
* [chandra2](https://heasarc.gsfc.nasa.gov/xamin/vo/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=votable&QUERY=select+ra%2Cdec%2Cobsid+from+chanmaster+where+contains%28point%28%27ICRS%27%2Cra%2Cdec%29%2CCIRCLE%28%27ICRS%27%2C106.181004%2C54.713402%2C0.3%29%29%3D1)
* [Gemini](https://archive.gemini.edu/jsonsummary/ra=106.181004/dec=54.713402/sr=300)
* [gemcheck](https://archive.gemini.edu/jsonsummary/ra=106.181004/dec=54.713402/sr=1800)
* [deimos](https://koa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=select+top+50+koaid%2Cra%2Cdec+from+koa_deimos+where+ra+between+105.88+and+106.48+and+dec+between+54.54+and+54.89)
* [esi](https://koa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=select+top+50+koaid%2Cra%2Cdec+from+koa_esi+where+ra+between+105.88+and+106.48+and+dec+between+54.54+and+54.89)
* [hires](https://koa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=select+top+50+koaid%2Cra%2Cdec+from+koa_hires+where+ra+between+105.88+and+106.48+and+dec+between+54.54+and+54.89)
* [kcwi](https://koa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=select+top+50+koaid%2Cra%2Cdec+from+koa_kcwi+where+ra+between+105.88+and+106.48+and+dec+between+54.54+and+54.89)
* [mosfire](https://koa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=select+top+50+koaid%2Cra%2Cdec+from+koa_mosfire+where+ra+between+105.88+and+106.48+and+dec+between+54.54+and+54.89)
* [nires](https://koa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=select+top+50+koaid%2Cra%2Cdec+from+koa_nires+where+ra+between+105.88+and+106.48+and+dec+between+54.54+and+54.89)
* [nirspec](https://koa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=select+top+50+koaid%2Cra%2Cdec+from+koa_nirspec+where+ra+between+105.88+and+106.48+and+dec+between+54.54+and+54.89)
* [lris](https://koa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=select+top+50+koaid%2Cra%2Cdec+from+koa_lris+where+ra+between+105.88+and+106.48+and+dec+between+54.54+and+54.89)
* [osiris](https://koa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=select+top+50+koaid%2Cra%2Cdec+from+koa_osiris+where+ra+between+105.88+and+106.48+and+dec+between+54.54+and+54.89)
* [ALFOSC](https://www.not.iac.es/observing/forms/fitsarchive/index.php?instrument=ALFOSC)
* [FIES](https://www.not.iac.es/observing/forms/fitsarchive/index.php?instrument=FIES)
* [NOTCam](https://www.not.iac.es/observing/forms/fitsarchive/index.php?instrument=NOTCam)
* [ESO](https://archive.eso.org/tap_obs/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+TOP+500+obs_collection%2Cinstrument_name%2Cdataproduct_type%2Cobs_id+FROM+ivoa.obscore+WHERE+INTERSECTS%28s_region%2CCIRCLE%28%27ICRS%27%2C106.181004%2C54.713402%2C0.0014%29%29%3D1)
* [Canada](https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+TOP+500+obs_collection%2Cinstrument_name%2Cdataproduct_type%2Cobs_id+FROM+ivoa.obscore+WHERE+CONTAINS%28POINT%28%27ICRS%27%2C106.181004%2C54.713402%29%2Cs_region%29%3D1+AND+obs_collection+NOT+IN+%28%27TESS%27%2C%27APASS%27%29)
* [desi-spec-dr1](https://www.legacysurvey.org/viewer/desi-spec-dr1/1/cat.json?ralo=106.14&rahi=106.22&declo=54.69&dechi=54.74)
* [SIMBAD](https://simbad.cds.unistra.fr/simbad/sim-tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+TOP+30+main_id%2Cra%2Cdec+FROM+basic+WHERE+1%3DCONTAINS%28POINT%28%27ICRS%27%2Cra%2Cdec%29%2CCIRCLE%28%27ICRS%27%2C106.181004%2C54.713402%2C0.05%29%29)
* [simbad10](https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?request=doQuery&lang=adql&format=csv&query=select+top+5+main_id%2Cra%2Cdec+from+basic+where+ra+between+106.176+and+106.186+and+dec+between+54.710+and+54.716)
* [gaiadr4](https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT%20TOP%201%20*%20FROM%20gaiadr4.nss_two_body_orbit%20WHERE%20source_id=987859623590422784)
