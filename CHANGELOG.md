# Changelog

All notable changes to this project are listed in this file. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [3.0.0] - 2026-12-14

### Fixes from earlier feedback (Milestone 4)

- **Peer review, @RunWithAI ([review](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/22)):** the Figure 1 caption said the sepal and petal plots were on the left and right, but they were stacked top and bottom. Changed `&` to `|` so the plots are side by side and match the caption. (`scripts/03_eda.py`, line 98; [#80](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/80))

- **Peer review, @AlexHe03 ([review](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/22)):** the report listed the four authors but not their affiliations. Added each author's affiliation (Master of Data Science, University of British Columbia). (`analysis/predict-iris-classification.qmd`, lines 3-11; [#86](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/86))

- **TA, Milestone 1 (release 0.0.1):** `CONTRIBUTING.md` did not explain how people without write access can contribute. Added a section on forking the repository, making a branch and opening a pull request across forks. (`CONTRIBUTING.md`, "Contributing if you are not on the core team"; [#85](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/85))

- **Peer review, @xyunpeng ([review](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/22#:~:text=In%20scripts/02_clean_validate_split.py%2C%20since%20the%20original%20Iris%20dataset%20contains%20150%20observations%2C%20adding%20a%20row%20count%20check%20could%20help%20detect%20incomplete%20data%20even%20when%20the%20class%20proportions%20remain%20balanced.)):** In `scripts/02_clean_validate_split.py`, the original Iris data set has 150 observations, so a row count check could detect incomplete data even when the species proportions stay balanced. Added a check that the raw data has exactly 150 rows (`EXPECTED_ROWS`), placed after the empty-row check. 
([`scripts/02_clean_validate_split.py`, lines 112-117](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/8cf3c7f75480754b2e3a674a407e1161e7f1cd38/scripts/02_clean_validate_split.py#L112-L117))
