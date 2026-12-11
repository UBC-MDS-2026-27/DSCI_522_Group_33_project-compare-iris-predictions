# Changelog

Every fix we made in response to feedback on earlier milestones, with who gave
the feedback, what we changed, and a link to the evidence.

<!--
To add a fix, copy one entry below and fill in each line:
  Feedback, From (TA, milestone N / peer review, @reviewer), Change, Evidence.
Link evidence to a pull request, a commit, an issue, or lines of code
(use a commit's permalink for lines, so the line numbers don't move).
Discuss overlapping feedback on issue #73 before fixing it.
-->

## Peer review

### 1. Figure 1 caption did not match the plot layout

- **Feedback:** The Figure 1 caption says "Sepal measurements (left) and petal
  measurements (right)", but `scripts/03_eda.py` combines the two plots with
  `sepal_plot & petal_plot`, which stacks them vertically.
- **From:** Peer review, @RunWithAI ([review comment](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/22#issuecomment-7528807770) on data-analysis-review-2026 #22)
- **Change:** Changed the caption to "Sepal measurements (top) and petal
  measurements (bottom)", which matches the figure.
- **Evidence:** PR [#78](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/78),
  commit [21333be](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/commit/21333be09f8e184cb2eb91c55f306563df3088be),
  [`predict-iris-classification.qmd` line 142](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/21333be09f8e184cb2eb91c55f306563df3088be/analysis/predict-iris-classification.qmd#L142)

### 2. Grammar and punctuation errors in the Discussion

- **Feedback:** The Discussion had subject-verb agreement and punctuation
  errors: "the petal model classify", "people wants", "Our finding meet", a
  full-width comma in "Iris Virginica，while", and "7 incorrect prediction".
- **From:** Peer review, @RunWithAI ([review comment](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/22#issuecomment-7528807770) on data-analysis-review-2026 #22)
- **Change:** Fixed every error listed, and proofread the rest of the
  paragraph: removed "As we can see that,", joined the sentence fragment that
  started with "Since", changed "try other model" to "tried other models", and
  wrote the species names in italics (*Iris versicolor*, *Iris virginica*) as
  in the rest of the report. We checked the numbers in the paragraph against the
  confusion matrices; they were correct and are unchanged.
- **Evidence:** PR [#78](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/78),
  commit [21333be](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/commit/21333be09f8e184cb2eb91c55f306563df3088be),
  [`predict-iris-classification.qmd` lines 169–176](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/21333be09f8e184cb2eb91c55f306563df3088be/analysis/predict-iris-classification.qmd#L169-L176)

### 3. Fisher citations did not match the References list

- **Feedback:** The text cites both (Fisher, 1936) and (Fisher, 1988), but the
  References list had only one Fisher entry, dated 1936 and describing the UCI
  data set; there was no 1988 entry.
- **From:** Peer review, @RunWithAI ([review comment](https://github.com/UBC-MDS-2026-27/data-analysis-review-2026/issues/22#issuecomment-7528807770) on data-analysis-review-2026 #22)
- **Change:** Split it into two references: Fisher (1936), the *Annals of
  Eugenics* paper that introduced the method, and Fisher (1988), the Iris data
  set in the UCI Machine Learning Repository. The Introduction's sentence about
  Fisher's method (line 50) keeps citing 1936. The two sentences about the data
  set now both cite 1988: line 73 already did, and line 94 was changed from 1936.
- **Evidence:** PR [#78](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/78),
  commit [21333be](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/commit/21333be09f8e184cb2eb91c55f306563df3088be),
  [`predict-iris-classification.qmd` line 94](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/21333be09f8e184cb2eb91c55f306563df3088be/analysis/predict-iris-classification.qmd#L94)
  and [lines 185–187](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/21333be09f8e184cb2eb91c55f306563df3088be/analysis/predict-iris-classification.qmd#L185-L187)
