# Earlier tests of the red star's orbit

The [current discussion of the mass discrepancy](Findings.md) supersedes the earlier mass interpretation. The following prediction tests are preserved for review. The [underlying calculations](../analysis/original/) include the scripts for validation, sensitivity and leverage.

## Does Gaia predict data withheld from the fit?

I fitted the 68 usable Gaia transits alone, froze the resulting orbit, position, proper motion and parallax, then predicted 30 east/north ground coordinates from Pan-STARRS, ZTF and 2MASS. I fitted only survey offsets and ZTF drift with the original Gaussian penalties. The resulting χ² was 29.3. A straight track fitted directly to the ground positions with the same allowances gave 93.6. Gaia alone also strongly prefers the orbit over a constant-acceleration model (χ² 49.8 versus 8,046). The ground positions are measurements from different instruments but use Gaia reference stars and previously chosen reductions. This is a retrospective prediction test, not a fully independent discovery.

## Could a lighter dark companion work?

I fixed each trial mass and reoptimized period, eccentricity, periastron time, orientation, parallax, position, proper motion and survey terms. I assumed negligible companion light and the [GAMS orbital estimate](https://gams-triage.org/object/987859623590422784/) of 0.17907 solar masses for the visible star. The GAMS orbit fails its significance cut. Its alternate FLAME mass is 0.21919. Neither mass is dynamically measured.

| Dark mass in Suns | Increase in χ², all data | Double Gaia errors | Omit 2015 Gaia scans |
|---:|---:|---:|---:|
|0.6|320.02|82.49|23.37|
|1.0|36.30|8.78|0.92|
|1.2|4.21|0.85|0.05|
|1.3|0.14|0.003|0.00|
|1.4|1.29|0.54|0.03|
|1.5|6.20|1.20|0.08|

Each column compares against its own free fit. Lower is better. These are local profile fits from three starting points, not probability estimates or an exhaustive search. The table shows how strongly the distinction between 1.0 and 1.3 Suns depends on 2015. The 0.6 case remains a poor fit even without those eight scans. With a visible mass of 0.25, the joint optimum moves from 1.324 to 1.420 Suns.

## The most consequential measurement

Keeping all ground data, I dropped each Gaia transit once. For 67 omissions the best mass stayed between 1.302 and 1.348 Suns for the 0.17907 assumption. The exception was **transit 40088468935320693 at 2015.8092**, the last usable scan before the fitted close passage. Its nine accepted detector measurements agree internally (χ² 6.87 for 8 degrees of freedom). No blend or multipeak flag was set. There is no clear reason to discard it. Splitting all transits into alternating detector measurements gave 1.295 and 1.345 Suns, with common scan systematics and ground data.

Without that transit, the optimizer runs into the eccentricity ceiling. The 1.915 value in the raw deletion output reflects the chosen ceiling of 0.997. It is not a separate mass measurement. Even with the scan included, fitting e = 0.995 gives 1.93 Suns at χ² 81.05 compared with 75.92 at e = 0.9025. This illustrates a weak upper constraint at very high eccentricity. Such fits require physical feasibility checks and priors before any inference. The original code capped eccentricity at 0.985. I would withdraw any categorical exclusion based on that upper tail.
