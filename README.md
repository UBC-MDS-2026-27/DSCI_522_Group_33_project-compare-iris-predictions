# Iris Species Classification Model

DSCI 522: Comparing Iris predictions

## Authors

- Ramandeep Kaur
- Peter Kim
- Jiaqi Feng
- Carine Ishimwe

## Summary

We analyse the Iris dataset from the UCI Machine Learning Repository to answer the question: “Are sepal measurements or petal measurements better for predicting the species of an iris flower?” We compare two logistic regression models: one uses petal length and width, and the other uses sepal length and width. For a fair comparison, both models use the same training and test sets. We compare their accuracy and confusion matrices and find that the petal model predicts species more accurately than the sepal model (96.7% vs 76.7% test accuracy). This suggests that researchers who are short on time in the field could measure petals alone and still identify iris species reliably, although our data set is small and we tested only one type of model.

## Project website and report

The project's website is at <https://ubc-mds-2026-27.github.io/DSCI_522_Group_33_project-compare-iris-predictions/>. It has this README as its homepage, the analysis report and an about page for the team.

Read the report [as a web page](https://ubc-mds-2026-27.github.io/DSCI_522_Group_33_project-compare-iris-predictions/analysis/predict-iris-classification.html) or [as a PDF](https://ubc-mds-2026-27.github.io/DSCI_522_Group_33_project-compare-iris-predictions/analysis/predict-iris-classification.pdf).

## How to run the analysis

We run the analysis in a Docker container, so everyone uses the same software and package versions. The image is published on Docker Hub at <https://hub.docker.com/r/lsfe79/dsci_522_group_33_project-compare-iris-predictions>.

### Setup

The first time you run the project, install and launch [Docker](https://www.docker.com/get-started/), then clone this repository and move into it:

```bash
git clone https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions.git
cd DSCI_522_Group_33_project-compare-iris-predictions
```

Run all of the commands below from the root of the repository, and make sure Docker is running before you start.

You do not need an SSH key to run the analysis: the key is only used to connect an editor such as Positron to the container over SSH, for development (see [CONTRIBUTING.md](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/main/CONTRIBUTING.md)). However, `docker-compose.yml` mounts the key file `~/.ssh/id_ed25519.pub` into the container, and if that file does not exist, Docker creates an empty folder with that name in its place. To avoid this, if you do not already have an SSH key at `~/.ssh/id_ed25519.pub`, create one with the command below and press Enter at each prompt:

```bash
ssh-keygen -t ed25519
```

Next, download the project image from Docker Hub:

```bash
docker compose pull
```

Each command in the next sections starts a one-off container from this image. The `--rm` option removes that container when the command finishes, and every output is saved in the repository folder on your computer.

### Run the whole analysis

Every step of the analysis is listed in the `Makefile`, so you can run the full pipeline inside the container with a single command:

```bash
docker compose run --rm analysis-env make all
```

The pipeline runs the four scripts in `scripts/` in order. It downloads the Iris data from the UCI Machine Learning Repository, which needs an internet connection. It then cleans, validates and splits the data, creates the exploratory figure and summary table, and trains and evaluates the petal and sepal models. Once the results are ready, it builds the project website into the `docs/` folder, where GitHub Pages publishes it: the homepage (this README), the report in HTML and PDF (`docs/analysis/predict-iris-classification.html` and `.pdf`) and the about page. After running it, commit and push `docs/` to update the website.

Make keeps track of which outputs are already up to date. When you run `make all` again, it only repeats the steps affected by a changed script or input file, and does nothing if nothing has changed. Each rule in the `Makefile` has a comment describing what it does.

### Start again from scratch

To remove all of the outputs the pipeline created, including the downloaded data, the processed data, the results and the website in `docs/`, run:

```bash
docker compose run --rm analysis-env make clean
```

After this, `make all` rebuilds everything from the beginning, including the website. Because `make clean` also deletes `docs/`, run `make all` again before you commit, so the website on GitHub Pages is not removed.

### Run the tests

The scripts use functions from the `src/` folder, and each of these functions has its own pytest tests in the `tests/` folder. To run all of the tests inside the container, run:

```bash
docker compose run --rm analysis-env uv run python -m pytest
```

## Contributing

For instructions on changing the project, see [CONTRIBUTING.md](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/main/CONTRIBUTING.md).

## Dependencies

The project environment runs in the Docker image configured by [`Dockerfile`](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/main/Dockerfile) and `docker-compose.yml`. Python package versions are recorded in [`pyproject.toml`](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/main/pyproject.toml) and [`uv.lock`](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/main/uv.lock).

## Licenses

The project code is licensed under the MIT License.

The analysis report is licensed under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0) License.

The Iris dataset is licensed under the Creative Commons Attribution 4.0 International (CC BY 4.0) License.

See [LICENSE.md](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/blob/main/LICENSE.md) for details.

## AI use statement

We used Claude and ChatGPT to debug code errors and to proofread for grammar and typos before team members reviewed the code. For the Methods section of our report, we used Anthropic Claude Opus 5.5 to help create placeholders and TODOs to structure the section, which were subsequently filled in by the authors. All AI-generated content was reviewed and edited by the authors so that no placeholders or TODO statements were left in the final report. 

Claude was also used to remove pycache files and update the gitignore to prevent these files from being uploaded (a Claude co-authored commit is viewable in [#91](https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions/pull/91). No other commits were made with generative AI. 

No system files or CLAUDE.md files were used.

## GitHub URL

<https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions>