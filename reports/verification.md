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
