# Reproduction guide

Run these commands from this directory. The supplied small files are a snapshot. All-sky raw partitions and large TESS image cubes stay with the upstream archives. The tables in ../data/results preserve the published checkpoint even when the working files here are regenerated.

## Offline

Install the dependencies in requirements.txt in a separate Python environment. These commands overwrite their matching derived tables in the current folder. Run them in a clean checkout.

```sh
python3 derive_redorbit.py
python3 spectest.py
python3 reorbit.py
python3 refitq.py
python3 rvorbit.py
python3 evaltiming.py
```

* `original/` contains the first red star's astrometric inputs and sensitivity tests. Run `python3 validation.py`, `python3 sensitivity.py` and `python3 leverage.py` inside that directory.
* `tri/epoch` and `tri/epochC` are Gaia along-scan transit data for the carbon candidate and wide neighbor. The orbital refits are independent calculations on the same Gaia observations. Added error floors are modeling choices.
* `q/` holds analogous transit data for other candidates. The rows for apparent single sources in refits.csv are controls. A spurious eccentric solution can fit training noise and predict worse than a five-parameter model.
* `rv/` contains Gaia RVS observations and derived velocity tests. `db_86.csv` holds the same double-lined transits as Gaia's RVS epoch double table.
* `etv.csv` and `alternative.csv` are event-level timing tables. `evaltiming.py` works offline from those. Regenerating individual eclipse times from image pixels requires TESS files.
* `targets.csv` maps local row numbers and components 1, 2 to full Gaia identifiers. Treat the identifiers as strings or exact 64-bit integers. Spreadsheet floating-point import corrupts the final digits.
* `fullmodels.csv` contains selected Gaia DR4 variability rows. `q.csv` contains selected NSS two-body orbit fields. `../data/provenance.csv` records public request URLs and checksums for directly retrieved inputs with local request records.

Quoted RMS values are descriptive. A held-out season is one group of adjacent sectors. Both primary and secondary minima use the same light curve and cannot be counted as independent experiments.

## ES 1056 spectroscopy

Run `python3 doubletest.py` followed by `python3 outertest.py` and `python3 esfig.py`. The figure is written to analysis/figures. The small observational data are included. See the velocity report for the distinction between the 12 training spectra and 19 test spectra.
