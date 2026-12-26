# Which signals survived alternative models?

We specified the [questions](test-plan.md) after seeing the original results. These are reanalyses of selected systems, with deliberately mismatched controls. The data support four long-period astrometric signals. Evidence for two of them in one field still leaves the stars' mutual binding uncertain.

| Source | Median period and central 95% interval, days | Smallest log evidence advantage over the best smooth model | Grid-search Δχ² over a cubic | Injections recovered within 15% |
|---|---:|---:|---:|---:|
| Carbon dwarf A | 1,268 (1,238–1,299) | 143 | 374 | 512/512 |
| Neighbour B | 1,826 (1,596–2,537) | 16 | 51 | 414/512 |
| ES 1056 B | 1,119 (1,095–1,142) | 93 | 257 | 512/512 |
| TIC 45523745 | 904 (888–920) | 52 | 196 | 512/512 |

The periods are conditional on the standard orbit model. The log advantages are minima over seven specified variants. The separate search uses a coarser period grid and correlated noise. Neither control, ES 1056 A nor TIC 45523742, preferred a long orbit in any variant. The controls have their own short signals. The smallest advantages are rounded, not formal error bounds.

## Model comparison

[Code](../analysis/orbitcompare.py) · [42 comparisons](../analysis/challenges/models.csv)

The fit projects out sky position, proper motion, parallax and third and fifth angle harmonics with a common flat nuisance measure after whitening. Smooth alternatives add no terms, two quadratic coefficients, or quadratic and cubic terms in days from J2017.5 divided by 1,000, projected on the scan. Orbit models add four sky coefficients of an eccentric Kepler orbit. Each extra linear coefficient has an independent zero-mean Gaussian prior of width 1 mas, varied to 0.3 and 3. This convenient projected prior is not an isotropic stellar population model.

For projected design D and data y, define K = DᵀD + I/τ² and b = Dᵀy. The log evidence gain is (bᵀK⁻¹b − log det(τ² K))/2. Integrate the likelihood ratio over log-uniform period 200–6,000 days, uniform phase and uniform area in the disk (e cos φ, e sin φ) up to e = 0.8. Another run weights eccentricity uniformly. A broad prior component and a local Student t proposal around each target's fit are mixed 1:3. Samples outside the domain have zero weight. Each of two independent repeats uses 16,384 draws per target, or 32,768 prior draws per control. Repeat discrepancies below 0.06 log units test integration stability only. Rare missed modes and imperfect priors remain possible.

The default adds 0.08 mas in quadrature to a transit error. Other runs add 0.12 mas shared within visit groups separated by gaps over two days, use a 0.20 mas floor instead, or omit the angle terms. Each variation changes one setting. We have no complete instrument covariance model. No likelihood for a spurious catalogue orbit, an unbound neighbour or a particular companion class enters the calculation.

## How much did cadence matter?

[Search and injections](../analysis/inject.py) · [Counts, including failures](../analysis/challenges/inject.csv)

At each actual sampling pattern we generated 512 series around the fitted cubic and 512 around the fitted Kepler motion with fresh grouped Gaussian noise. We used the same grid of 181 log periods times 25 eccentricity and phase combinations on real and simulated visits and compared unpenalized maximum fit improvements. No full-data cubic simulation matched the corresponding real improvement in any of the four targets. Zero exceedances in 512 trials do not establish a zero population error rate. The simulations condition on the fitted signals. They do not model survey selection, unknown blends or all correlated errors.

**What can zero of 512 tell us?** For each full series separately, fix the observed gain, fitted cubic, scan pattern, noise model and grid. If a new simulation exceeds or equals that gain with probability p, then 512 independent trials all miss it with probability (1 − p) to the power 512. The exact one-sided 95% upper limit on that simulation probability is `1 - 0.05**(1/512)`, or 0.5834%. This measures finite simulation uncertainty. It does not account for target selection, model misspecification, alternative astrophysical explanations or testing several sources. It cannot give the probability that a companion is a white dwarf or that the system is bound.

**B is fragile.** The first 54 of 73 visits alone hit the 6,000-day cap. 138/512 cubic simulations equalled or exceeded that improvement. Just 31/512 orbit injections cleared that early sample's 99th-percentile cubic threshold. With all 73 visits, all 512 injections cleared it, but 98 missed the injected period by more than 15%. The 0.20 mas model extends the upper 97.5% quantile to 3,888 days. The earlier failed [backward forecast](carbon-pair.md) remains relevant. The data favour a second orbit under these assumptions and constrain its duration much less tightly than A's.

## Companion and wide-orbit limits

[Calculation](../analysis/companion.py) · [Mass and velocity summaries](../analysis/challenges/physical.csv) · [Flux alternatives](../analysis/challenges/limits.csv) · [Binding scenarios](../analysis/challenges/wide.csv)

For each component and noise variant we drew 8,192 parameter sets from the weighted orbit calculations, including the conditional Gaussian coefficients and covariances. At an assumed 0.62 solar mass visible star and zero secondary light, A gives a companion of **0.592 (0.537–0.653) solar masses** and a line-of-sight velocity semi-amplitude of **10.20 (9.53–10.89) km/s**. The wider noise floor changes the mass interval to 0.504–0.685. A nonzero light fraction changes the dynamical interpretation. The predicted semi-amplitude concerns one inner orbit, far larger than the relative velocity needed to test binding.

Using the [mean dwarf sequence](carbon-mass.md), we maximized the photocentre mass function on grids of one or two companions of 0.09–0.90 solar masses each in steps of 0.005. Each configuration must use at most half the total G light and less than all the Ks light. A stricter variant caps Ks at half. The envelope is interpolated over 121 parallax values. At 0.62 solar masses, neither normal single nor normal double companions reached A's inferred value in any of the 8,192 default draws. Dim both members of the sub-binary by one magnitude in both bands and 7,919 draws pass the envelope test. A single star can pass in some low-primary-mass, underluminous scenarios. These counts measure feasibility in a chosen grid. They say nothing about the frequency of such stars. A faint remnant remains plausible. Neither its spectral type nor mass transfer is established.

For a total of 2 solar masses, separation equal to the projected value and independent orbital fits at a common mean distance, median transverse speed is 0.435 km/s and median escape speed is 0.693 km/s. The median remaining allowance for relative systemic radial speed is 0.540 km/s, setting impossible draws to zero. At 1.5 times the projected separation it falls to 0.363 km/s. With a fixed 0.5 km/s radial difference the energy inequality holds for 5,209/8,192 draws at projected separation and 856/8,192 at 1.5 times that distance. At 1 km/s it holds for none of these draws. Unknown depth, velocity, total mass, residual inter-source errors and the population of unrelated stars preclude a binding probability.

## Roman field check

[Code](../analysis/romanfield.py) · [Control residuals](../analysis/challenges/fieldcv.csv) · [Both target transfers](../analysis/challenges/fieldtransfer.csv)

We excluded both targets and fitted robust planes to each gradient edge in the 37 selected field stamps. The earlier stamp selection includes a trace-length cut. Median absolute leave-one-out discrepancies were 0.48 and 0.41 pixel, with extremes of 10.5 and 20 pixels. Applying the planes instead of each target's smoothed edges moves the nominal 850 nm locations to 853 and 853 nm, and 1,550 nm to 1,565 and 1,559 nm. This comparison mixes edge definitions, source colours and field geometry. It cannot provide an absolute wavelength calibration. The [commissioning spectra](roman.md) support distinct traces and broad colours. We withhold molecule-specific conclusions.

## Reproduce

From analysis/ run `python3 orbitcompare.py`, `python3 inject.py`, `python3 companion.py path/to/EEM_dwarf_UBVIJHK_colors_Teff.txt` and `python3 romanfield.py`. Use the version and checksum in the earlier [mass test](carbon-mass.md). Draw arrays are generated locally. Small floating-point changes can affect sampled posterior summaries, particularly near the limits of the period search.
