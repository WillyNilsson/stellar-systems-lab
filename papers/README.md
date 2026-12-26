# Three astronomy manuscripts for author review

Willy Nilsson · 26 December 2026

These are public working drafts. No article has been submitted to certXiv. The public records document the underlying analyses, including unsuccessful tests. They do not establish priority for a discovery. Each paper describes the use of OpenAI Codex in the research and writing.

## What is worth reviewing first

1. **Eclipse timing, folder 02.** The most persuasive test uses TESS measurements to check a prediction from Gaia. All four withheld seasons favour the same orientation for TIC 45523745. The contrary results for ES 1056 B illustrate the effects of blending and short coverage. The strong timing result concerns one inner triple.
2. **Carbon dwarf, folder 01.** The contribution is the connection between Islam's candidate 591 and the FAST carbon classification, together with the orbital and luminosity tests. The original classification of A and the prior pair entry belong to the cited authors. The remnant type, common origin and outer binding are unconfirmed. The one-sided upper limit in section 5 applies only to the fitted drift simulations.
3. **Gaia search, folder 03.** This is a methods and catalogue paper. The four unmatched pairs are outside two specified comparison sets. Two are historical visual doubles. The other fields also have previous records. Avoid an inference of first discovery.

The original red target, Gaia 987859623590422784, is a different object from the carbon dwarf. [Removing 2015](https://github.com/WillyNilsson/stellar-systems-lab/blob/v1.1.0/reports/secondary-tests.md#original-red-star) sharply weakens the massive companion case. The stellar chemistry is unresolved. The evidence does not justify a separate classification paper.

## Files and publication status

Each numbered folder contains a five-page PDF, a standalone manuscript.md and a references.bib. The source begins with the title, byline and abstract. The data rows between the chart comments are the values drawn in the PDF. The rest of the tables are ordinary Markdown. The carbon folder also includes the full DESI credits. Keep them with the paper and review acknowledgement requirements before release.

The public [repository](https://github.com/WillyNilsson/stellar-systems-lab) contains the observations, provenance and code. Use [the v1.1.0 analysis](https://doi.org/10.5281/zenodo.25645229) to cite the software. Its release commit is 1dba7b00b5469c816f1ecdde295527c99fa77b57. The [earlier snapshot](https://doi.org/10.5281/zenodo.25644941) predates the additional tests. Changes on main through c07e1a5 concern citation information and interpretation only. The DOI on the PDF pages belongs to the research archive. It is not a journal article identifier.

## Reproduction

Run these commands from the root of the public v1.1.0 archive with Python 3. They require the standard library only. The same three files are listed in certxiv.json.

```sh
python3 -ISB verify_carbon.py
python3 -ISB verify_clocks.py
python3 -ISB verify_survey.py
```

| Check | Starting material and result | Separate work needed for a full reproduction |
| --- | --- | --- |
| Carbon | Checks the FAST excerpt against row 591, solves the zero-light mass and reruns the orbital search on the observed visits | Raw optical classification, full catalogue comparison, simulation draws and light budgets |
| Clocks | Recomputes predicted delays and held-out comparisons from measured times and line centres | Image and spectrum extraction and target selection |
| Survey | Reapplies cuts on the broad samples and checks comparison counts, prior matches and velocity scores | Rebuilding the sky search and spectral template fitting |

The full [reproduction notes](https://github.com/WillyNilsson/stellar-systems-lab/blob/v1.1.0/reports/verification.md) describe additional dependencies and upstream files. The figure inputs are analysis/challenges/inject.csv, analysis/challenges/clockcheck.csv and survey/results/priorpairs.csv in the release. All data remain subject to the source terms in [SOURCES.md](https://github.com/WillyNilsson/stellar-systems-lab/blob/v1.1.0/SOURCES.md).

To rebuild the PDFs, run `python3 render.py` here with ReportLab 5.2.0 and the fonts specified at the top of the file. The editable sources require no rendering software to read.
