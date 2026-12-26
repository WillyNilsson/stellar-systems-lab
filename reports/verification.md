# Verification of the final research snapshot

On December 26, 2026 UTC we exported a clean copy of the analysis, pointed it to the full files from the original archives and reran the following checks. Passing them supports reproducibility of the calculations. It cannot certify the physical interpretation.

| Check | Result |
|---|---|
| Input integrity | SHA-256 and length match the recorded small archive inputs. The two large Roman products and four VLT detector frames were checked against their separate manifests. |
| VLT | Every included array in all four cropped exposures matched the original compressed FITS files after extraction. |
| Roman | Both local cutouts, all 44 field stamps (the target B stamp is excluded from calibration) and both tables of predicted positions were reproduced from the two ASDF files. The position and flux tables matched the saved measurements. |
| Carbon archives | The published ZIP, FAST table, model grid and UV archive responses reproduced the logged comparisons. |
| ES 1056 | The relative-motion and velocity stress tests matched the logs, including the case where the prediction gets worse. |
| Additional pairs | The alternate-minimum tests and single-line velocity checks matched for the extended sample. |
| SuperWASP | The two-camera timing offsets, sign tests and night-wise phase tests matched in the portable analysis directory. |
| All sky | Coverage, input counts and selection results passed the survey checker. A previous full local rerun also reproduced the observed and displaced-sky tables. |

For a fast offline check run `python3 verify.py` in [analysis](../analysis/) and separately in [survey](../survey/). The full repeat commands and upstream sources are linked in the [reproduction guide](../analysis/README.md). Archive records retained as direct links include large image products, the original all-sky partitions and published tables, with exact identifiers or hashes where available. Login details and personal correspondence are excluded.

## Version 1.1.0 · short offline replays

Run from the root with a standard Python 3 interpreter. The [configuration](../certxiv.json) specifies the scripts in order. All three run without third-party imports or a network connection. The project has not undergone external certification.

1. [Carbon](../verify_carbon.py) verifies the FAST excerpt against row 591, computes the published photocentre mass function and solves a zero-light companion mass. A separate sequential whitening and Gram-Schmidt implementation scans 4,525 shapes against the actual transit data, including the early failure on B.
2. [Clocks](../verify_clocks.py) derives light times from Gaia orbital elements, refits withheld TESS seasons from eclipse measurements and the scan-controlled velocity comparison from the extracted line centres and angles.
3. [Survey](../verify_survey.py) applies the thresholds to the broad candidate tables and local comparison data, recomputes prior-pair overlaps and checks the held-out velocity score totals and permutation counts.

These short checks do not regenerate the raw images, spectral line measurements, full sky catalogue, simulations, or numerical integration. [Orbit tests](challenges.md), [secondary tests](secondary-tests.md) and [sky tests](../survey/follow-up.md) contain the full commands. The updated analysis manifest has 306 inputs. The earlier baseline remains available at [Zenodo](https://doi.org/10.5281/zenodo.25644941).
