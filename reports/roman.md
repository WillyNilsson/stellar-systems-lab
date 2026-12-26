# A Roman prism spectrum for each star of the carbon pair

The [carbon dwarf](carbon-pair.md) and its wide neighbour both appear in a public Roman Wide Field Instrument commissioning observation. **We extracted two distinct infrared spectra from the same exposure.** The line of sight to each inner companion remains unresolved. There is no separate detection of a white dwarf. This is a new piece of evidence in this project. Priority in the literature is undetermined.

![F158 direct image, measured prism traces and count profiles](../figures/roman-pair.png)

## Where to find the observations

The [MAST cone response](../analysis/ex/mastC1) identifies two Level 2 products from Roman commissioning programme 1022, detector WFI14, on 2026 November 12 UTC. These are large binary downloads from STScI.

| Record | Identifier | Exposure |
|---|---|---:|
| [Prism, MAST 455486420](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0102209015001001001_0001_wfi14_prism_cal.asdf) | r0102209015001001001_0001_wfi14_prism | 149.09 s |
| [Direct F158, MAST 455486427](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0102209016001001001_0001_wfi14_f158_cal.asdf) | r0102209016001001001_0001_wfi14_f158 | 107.52 s |

The field was observed to study stray light. These are slitless observations. A record at the target coordinates establishes that the field was observed. Identifying actual spectra requires locating the stars on the detector, measuring where dispersion moves their light, and checking for overlap.

## Are these the right stars?

We propagated [Gaia DR3 field positions](../analysis/roman/dr3.tsv) with proper motions to the exposure times and transformed them with each image's WCS. Small parallax shifts and orbital motion were neglected. The two predicted positions land within 0.6 pixel of the direct-image peaks. The direct cores have saturation flags and were used only for identification.

For each of 43 other stars with a measured track in the detector stamps we tried to locate the brightest local trace. We kept 37 passing size, straightness and tilt cuts and fitted a robust plane for displacement across the detector. Neither target was used in this fit. Their trace positions are predictions from the model. The observed trace centres come from separate quadratic fits to the columns of the dispersed light.

| Star | Direct peak, x and y | Predicted trace x | Measured x | Difference | Length in pixels |
|---|---|---:|---:|---:|---:|
| A · 1406625501955834368 | 141, 3919 | 58.41 | 58.62 | +0.21 | 190.81 |
| B · 1406625536315572608 | 248, 3909 | 166.83 | 167.07 | +0.24 | 189.93 |

The two tracks are separated by about 108 columns, far more than the aperture widths. They have the expected relative heights and similar slopes. Leaving out one field star at a time gave a median absolute error of 0.20 pixel. **Four of the 37 leave-one-out errors exceeded 10 pixels**, as can happen if the brightest nearby trace belongs to another object. RMS including those failures was 32 pixels. The two target matches, alignment of both endpoints and the direct image support the associations. See [field fits](../analysis/roman/anchors.csv), [target positions](../analysis/roman/tracepos.csv) and [controls](../data/results/roman-anchorslog.txt).

## Which measurements are trustworthy?

* **Detection.** We estimate a sky background on each row, 16–27 columns from the trace. Sum the central 14 pixels with fractionally weighted edges. Pixels marked unusable or saturated are excluded. Rows with such a flag within three columns of the centre are omitted from comparisons, three of 191 on A and eight of 190 on B. No selected trace core had a saturation flag.
* **Data quality.** At least one central pixel carries a JUMP_DET flag on every in-band row of each star. The principal extraction keeps those pipeline slope estimates unless marked unusable or saturated. A second extraction using only wings 4–10 pixels away and excluding all three flag types recovers the broad shape, with correlations 0.975 and 0.983 between 835 and 1,700 nm. The wing measurements cannot calibrate the cores. Formal error columns ignore correlations and systematic errors. [Wing check](../data/results/roman-winglog.txt).
* **Wavelength.** We fitted smoothed edges to each trace. We integrated the reciprocal of the [NASA field-centre dispersion](https://science.nasa.gov/mission/roman-space-telescope/wfi-technical/) and stretched it between the WFI14 witness-sample edges, 757.72 and 1,817.44 nm. The traces are several pixels longer than the centre prediction. Wavelength decreases with detector row in this extraction. Field variation, edge estimates and the especially uncertain red end above 1.6 µm limit accuracy. This is an approximate registration.
* **Comparison with other instruments.** A shape comparison divides by wavelength, nominal effective area and dispersion per pixel, then fits one overall scale. The median fractional mismatches with smoothed Gaia XP in 805–985 nm are 6.3% on A and 7.2% on B. B agrees with smoothed DESI to 7.0% over 805–965 nm. Reversing the wavelength axis gives 15.7%, 24.3% and 22.8% respectively. The reversed axis can give higher raw correlation for B, but substantially worse proportional agreement. This supports a broad wavelength orientation. Individual absorption features need a better calibration. [Both directions and three apertures](../analysis/roman/shapes.csv).
* **Broad flux ratios.** Varying the extraction half-width between four, seven and eleven pixels changes the median ratio by under 1% in each broad interval. The ratio A/B is about 1.25 in 1.2–1.3 µm and 1.20 in 1.5–1.6 µm. [Ratio table](../analysis/roman/ratio.csv). Both measurements come from one exposure and share instrumental errors.

The rates have no absolute flux calibration. Residual flat-field effects, scattered light, unmodelled overlapping spectra, jumps and detector geometry can mimic structure. See the [Roman commissioning cautions](https://roman-docs.stsci.edu/roman-news-hub/roman-commissioning-datasets/commissioning-data-considerations). The published FAST observation remains the evidence for carbon. We make no new abundance or temperature claim from the prism.

## Reproduce

From the analysis directory, use the included cutouts to run `python3 romanchor.py`, `python3 romantrace.py`, `python3 romcheck.py`, `python3 romdqlim.py` and `python3 romanfig.py`. The two row-by-row extractions are [trace A](../analysis/roman/trace_A.csv) and [trace B](../analysis/roman/trace_B.csv). For the comparison mask select rows with inband true and bad_core zero. The net7 column is background-subtracted detector rate. Off-band wavelengths are extrapolations for display bookkeeping and carry no scientific meaning.

To repeat the detector cutouts, place the [two full files](../data/roman-raw.csv) in the listed analysis-relative paths. Verify their hashes. In an environment with roman-datamodels 1.2.0, asdf 6.0.0, asdf-astropy 0.12.0 and gwcs 1.0.4 added, run `python3 romancut.py`. Products go into roman/rebuilt/. Detector columns 0–459 and rows 3570–4087 are saved with zero-based numbering. The WCS projections and comparison stamps are regenerated from the original observations.
