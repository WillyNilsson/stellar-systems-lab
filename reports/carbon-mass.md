# What could move the carbon dwarf?

The measured orbit favours a very faint companion to the [carbon dwarf](carbon-pair.md). A white dwarf is a natural explanation. A complex multiple or an erroneous stellar model remains possible. **The companion has no direct spectral identification.**

## The scale of the orbit

At fixed luminosity, an ordinary companion contributes both gravity and light. The light pulls the measured position back toward the system's centre of mass, making the apparent orbit smaller. For two unresolved objects with constant brightness, Kepler's law gives

    f = (a₀ / ϖ)³ / P² = (M₁ + M₂) × |M₂ / (M₁ + M₂) − β|³

Here the photocentre axis and parallax are in the same angular units, P is in years, masses are solar, and β is the fraction of total G-band flux from the companion. This is the astrometric mass-function argument used in [Gaia white dwarf searches](https://doi.org/10.3847/2041-8213/ad5e63). The light test below is a simplified calculation specific to these stars.

| Assumptions or measurements | A, carbon star | B, neighbour |
|---|---:|---:|
| Integrated absolute G before correcting for dust | 7.15 | 7.78 |
| Integrated absolute Ks before correcting for dust | 4.65 | 4.93 |
| Adopted Gaia model mass for the visible star | 0.620 | 0.593 |
| Angular orbit divided by parallax in AU | 1.1855 | 0.7086 |
| Photocentre mass function | 0.1372 | 0.0164 |
| Required dark companion mass at those inputs | 0.584 | 0.221 |
| Companion mass if it supplied 5% of the G light | 0.679 | 0.274 |
| Companion mass if it supplied 10% of the G light | 0.789 | 0.334 |

The [Gaia mass catalogue](../analysis/q/carbon_sm.csv) gives A's nominal companion about 0.554 solar masses using its own modelling. Our 0.584 uses the [tabulated orbital parameters](../analysis/q/carbon_nr.csv) and a fixed visible mass directly. It does not combine the different measurements or the fitted parameters' covariance. Both numbers are conditional. A carbon-rich star need not follow ordinary single-star photometric mass calibrations.

## Can ordinary stars mimic it?

We interpolated the [Mamajek mean dwarf sequence, version 2022.04.16](https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt) in mass and G magnitude, attributed to [Pecaut & Mamajek (2013)](https://doi.org/10.1088/0067-0049/208/1/9) with later online updates. We used the observed total G luminosity to convert each trial companion to a flux fraction. Only cases where the named star contributes at least half the total G light were kept. The mass grid for one companion spans 0.09–1.2 solar masses. For an unresolved sub-binary each mass spans 0.09–0.90 and can vary separately. Ks is included for context. It is not imposed as an extra fit constraint.

* For A at its adopted visible mass the **largest** mass function on the single ordinary dwarf grid was **0.0281**, against **0.1372** measured. Two ordinary dwarfs on the unequal-mass grid reached 0.0923. Using three equal stars allowed 0.160. Thus other hierarchies can imitate the scale.
* For B one ordinary dwarf can reach 0.0176, just above the 0.0164 measured. There is no comparable requirement for a faint stellar remnant on B's side.
* Reducing A's orbit size by two quoted errors while simultaneously increasing both parallax and period by two quoted errors gives 0.1036. That is a stress case with no statistical interpretation. At a 0.35 solar mass primary, one ordinary dwarf can reach 0.0636. A sub-binary can reach 0.1734. Dimming the companion sequence by a magnitude also allows two ordinary stars to match the nominal signal even at the adopted primary mass. Metallicity, extinction, unusual composition and unresolved light affect these estimates.

This test makes a white dwarf worth considering. The data cannot establish that it transferred carbon to A. The measured orbit follows the centre of light and does not by itself count every star.

## Can ultraviolet data decide?

The [GALEX cone query](../analysis/ex/galexcone) returned no entries near A. The closest of the three [distinct field centres in the pointing search](../analysis/ex/galcentersC1) was 0.804° away. [GALEX's field diameter](https://archive.stsci.edu/missions-and-data/galex) was about 1.25°. The [completed MAST footprint search](../analysis/ex/mastC1) includes no GALEX, HST or JWST record within 18 arcseconds of the target. **There is no useful GALEX upper limit here.** Neither a hot companion nor a cool one is excluded by this gap. This field differs from the original red star, which does have GALEX coverage.

After correcting an unsupported CSV format request, HEASARC returned successful VOTables with zero Swift master pointings within 0.28° and zero XMM master pointings within 0.4° of C1. These are pointing checks. The matching original-red-star queries found one Swift pointing and zero XMM ones. The Swift pointing was already checked and gave zero local exposure. MAST returned 24 records at ES 1056 and 44 at TIC 89062612. Both fields include GALEX observations. The separate MAST request for the first carbon candidate C0 timed out. The [archive summaries](../data/results/uvstat.txt) and [input manifest](../data/provenance.csv) preserve successful results.

## Reproduce

From the analysis directory run `python3 uvstat.py`. For the stellar model comparison download the linked stellar sequence and run `python3 carbonmass.py /path/to/EEM_dwarf_UBVIJHK_colors_Teff.txt`. The [sequence hash and outputs](../data/results/masslight.txt), [mass versus light fraction](../analysis/masslight.csv), [equal-mass grids](../analysis/maxlight.csv), [unequal pair grids](../analysis/unresolved.csv) and [2MASS photometry](../analysis/q/carbon1tmass) are preserved.
