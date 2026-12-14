# Changelog

All notable changes to this project are listed in this file. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [3.0.0] - 2026-12-14

### Fixes from earlier feedback (Milestone 4)

- **Peer review, @RunWithAI ([review](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/22)):** the Figure 1 caption said the sepal and petal plots were on the left and right, but they were stacked top and bottom. Changed `&` to `|` so the plots are side by side and match the caption. (`scripts/03_eda.py`, line 98; [#80](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/80))
- **Peer review, @AlexHe03 ([review](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/22)):** the report listed the four authors but not their affiliations. Added each author's affiliation (Master of Data Science, University of British Columbia). (`analysis/predict-iris-classification.qmd`, lines 3-11; [#86](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/86))
- **TA, Milestone 1 (release 0.0.1):** `CONTRIBUTING.md` did not explain how people without write access can contribute. Added a section on forking the repository, making a branch and opening a pull request across forks. (`CONTRIBUTING.md`, "Contributing if you are not on the core team"; [#85](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/85))
- **Peer review, @RunWithAI ([review](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/22#issuecomment-7528807770)):** the Discussion had grammar and punctuation errors ("the petal model classify", "people wants", "Our finding meet", a full-width comma, "7 incorrect prediction"). Fixed them and proofread the rest of the paragraph, including italicizing the species names as in the rest of the report. (`analysis/predict-iris-classification.qmd`, [lines 169-176](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/21333be09f8e184cb2eb91c55f306563df3088be/analysis/predict-iris-classification.qmd#L169-L176); [#78](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/78))
- **Peer review, @RunWithAI ([review](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/22#issuecomment-7528807770)):** the text cited (Fisher, 1936) and (Fisher, 1988), but the reference list had only one Fisher entry. Split it into Fisher (1936), the *Annals of Eugenics* paper, and Fisher (1988), the UCI Iris data set, and changed the citation of the data set in Methods from 1936 to 1988. (`analysis/predict-iris-classification.qmd`, [line 94](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/21333be09f8e184cb2eb91c55f306563df3088be/analysis/predict-iris-classification.qmd#L94) and [lines 185-187](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/21333be09f8e184cb2eb91c55f306563df3088be/analysis/predict-iris-classification.qmd#L185-L187); [#78](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/78))

### Added

- A Makefile that runs the whole analysis, renders the report and publishes it with `make all`, deletes what it made with `make clean`, and runs the tests with `make test`.
- The function `download_and_extract_zip()` in `src/`, used by `scripts/01_download_data.py`, with pytest tests in `tests/`.
- pytest in the environment.

## [2.0.0] - 2026-12-06

Milestone 3: the analysis split into four scripts with command-line arguments, data validation, and the report showing the scripts' results.

## [1.0.0] - 2026-11-27

Milestone 2: the analysis in a Docker container, and the report on GitHub Pages.

## [0.0.1] - 2026-11-22

Milestone 1: the first version of the analysis report.
