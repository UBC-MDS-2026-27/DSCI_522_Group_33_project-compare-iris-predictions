# Iris Species Classification Model

DSCI 522: Comparing Iris predictions

## Authors

- Ramandeep Kaur
- Peter Kim
- Jiaqi Feng
- Carine Ishimwe

## Summary

We analyse the Iris dataset from the UCI Machine Learning Repository to answer the question: “Are sepal measurements or petal measurements better for predicting the species of an iris flower?” We compare two logistic regression models: one uses petal length and width, and the other uses sepal length and width. For a fair comparison, both models use the same training and test sets. We compare their accuracy and confusion matrices and find that the petal model predicts species more accurately than the sepal model (96.7% vs 76.7% test accuracy). This suggests that researchers who are short on time in the field could measure petals alone and still identify iris species reliably, although our data set is small and we tested only one type of model.

## Rendered report

View the rendered report at <https://ubc-mds-2026-27.github.io/DSCI_522_Group_33_project-compare-iris-predictions/>.

## How to run the analysis

We run the analysis in a Docker container, so everyone uses the same software and package versions. The image is published on Docker Hub at <https://hub.docker.com/r/lsfe79/dsci_522_group_33_project-compare-iris-predictions>.

### Setup

The first time you run the project, install and launch [Docker](https://www.docker.com/get-started/), then clone this repository and move into it:

```bash
git clone https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions.git
cd DSCI_522_Group_33_project-compare-iris-predictions
```

Run all of the commands below from the root of the repository, and make sure Docker is running before you start.

You do not need an SSH key to run the analysis: the key is only used to connect an editor such as Positron to the container over SSH, for development (see [CONTRIBUTING.md](CONTRIBUTING.md)). However, `docker-compose.yml` mounts the key file `~/.ssh/id_ed25519.pub` into the container, and if that file does not exist, Docker creates an empty folder with that name in its place. To avoid this, if you do not already have an SSH key at `~/.ssh/id_ed25519.pub`, create one with the command below and press Enter at each prompt:

```bash
ssh-keygen -t ed25519
```

Next, download the project image from Docker Hub:

```bash
docker compose pull
```

Each command in the next sections starts a one-off container from this image. The `--rm` option removes that container when the command finishes, and every output is saved in the repository folder on your computer.

### Run the analysis scripts

The analysis is split into four scripts in the `scripts/` folder. Run them in the order shown, because each script uses the files written by the script before it.

The first script downloads the zipped Iris data from the UCI Machine Learning Repository and extracts it into `data/raw/`:

```bash
docker compose run --rm analysis-env uv run python scripts/01_download_data.py --url https://archive.ics.uci.edu/static/public/53/iris.zip --write-to data/raw
```

The second script cleans and validates the raw data, then splits it into a training set and a test set. It uses a fixed random seed, so the split is the same every time. It writes `iris_clean.csv`, `iris_train.csv` and `iris_test.csv` to `data/processed/`:

```bash
docker compose run --rm analysis-env uv run python scripts/02_clean_validate_split.py --raw-data data/raw/bezdekIris.data --write-to data/processed --seed 522
```

The third script performs exploratory data analysis on the training set. It saves a scatter plot of the measurements by species to `results/figures/` and a summary table to `results/tables/`:

```bash
docker compose run --rm analysis-env uv run python scripts/03_eda.py --training-data data/processed/iris_train.csv --figure-to results/figures --table-to results/tables
```

The fourth script fits the petal and sepal logistic regression models on the training data and evaluates them on the test data. It saves the fitted models to `results/models/`, and the accuracy table and confusion matrices to `results/tables/`:

```bash
docker compose run --rm analysis-env uv run python scripts/04_fit_evaluate_models.py --training-data data/processed/iris_train.csv --test-data data/processed/iris_test.csv --model-to results/models --table-to results/tables
```

### Render the report

The report reads the figures and tables that the scripts saved in `results/`, so render it only after all four scripts have finished:

```bash
docker compose run --rm analysis-env uv run quarto render analysis/predict-iris-classification.qmd
```

The rendered report is written to `analysis/predict-iris-classification.html`. To update the version published on GitHub Pages, copy it into the `docs/` folder:

```bash
cp analysis/predict-iris-classification.html docs/index.html
```

On Windows, run this command in Git Bash or PowerShell. In Command Prompt, use `copy analysis\predict-iris-classification.html docs\index.html` instead.

## Contributing

For instructions on changing the project, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Dependencies

The project environment runs in the Docker image configured by [`Dockerfile`](Dockerfile) and `docker-compose.yml`. Python package versions are recorded in [`pyproject.toml`](pyproject.toml) and [`uv.lock`](uv.lock).

## Licenses

The project code is licensed under the MIT License.

The analysis report is licensed under the Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0) License.

The Iris dataset is licensed under the Creative Commons Attribution 4.0 International (CC BY 4.0) License.

See [LICENSE.md](LICENSE.md) for details.

## AI use statement

We used Claude and ChatGPT to debug code errors and to proofread for grammar and typos before team members reviewed the code. For the Methods section of our report, we used Anthropic Claude Opus 5.5 to help create placeholders and TODOs to structure the section, which were subsequently filled in by the authors. All AI-generated content was reviewed and edited by the authors so that no placeholders or TODO statements were left in the final report.

No system files or CLAUDE.md files were used.

## GitHub URL

<https://github.com/UBC-MDS-2026-27/DSCI_522_Group_33_project-compare-iris-predictions>