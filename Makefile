# Makefile for the Iris species classification analysis
#
# Run every command from the root of the repository, inside the container:
#
#   docker compose run --rm analysis-env make all     # run the whole analysis
#   docker compose run --rm analysis-env make clean   # delete everything it made
#   docker compose run --rm analysis-env make test    # run the tests
#
# Each rule says which files a step makes (left of the colon) and which files
# it needs (right of the colon). Make reruns a step only when one of the files
# it needs is newer than the files it makes.
#
# Our Dockerfile does not put /opt/venv/bin on the PATH, so every Python and
# Quarto command starts with `uv run`, which uses the project's environment.
#
# Steps that make several files use `&:` (a "grouped target", GNU Make 4.3+):
# it tells Make that one run of the command makes all of those files.

# These targets are names for groups of steps, not files.
.PHONY: all publish clean test


# Where the zipped Iris data is downloaded from (UCI Machine Learning Repository)
DATA_URL := https://archive.ics.uci.edu/static/public/53/iris.zip


# Run the whole analysis, from downloading the data to publishing the report.
all: publish


# 1. Download the zipped Iris data from UCI and extract it into data/raw/.
# Reruns if the download script or the function it uses changes.
data/raw/bezdekIris.data: scripts/01_download_data.py src/download_and_extract_zip.py
	uv run python scripts/01_download_data.py \
		--url $(DATA_URL) \
		--write-to data/raw


# 2. Validate and clean the raw data, then split it into training and test
# sets with a fixed seed, so the split is the same every time.
# Reruns if the data, the script or the function it uses changes.
data/processed/iris_clean.csv data/processed/iris_train.csv data/processed/iris_test.csv &: \
		data/raw/bezdekIris.data scripts/02_clean_validate_split.py \
		src/find_target_correlations.py
	uv run python scripts/02_clean_validate_split.py \
		--raw-data data/raw/bezdekIris.data \
		--write-to data/processed \
		--seed 522


# 3. Exploratory data analysis on the training set: the scatter plots of
# the measurements by species, and the summary table by species.
# Reruns if the data, the script or the function it uses changes.
results/figures/species_scatter_plots.png results/tables/train_summary.csv &: \
		data/processed/iris_train.csv scripts/03_eda.py \
		src/summarize_by_species.py
	uv run python scripts/03_eda.py \
		--training-data data/processed/iris_train.csv \
		--figure-to results/figures \
		--table-to results/tables


# 4. Tune and fit the petal and sepal models on the training set, evaluate
# them on the test set, and save the models, accuracies, confusion matrices
# and the C values tried (the report lists them in its Methods section).
# Reruns if the data, the script or the function it uses changes.
results/models/sepal_model.pickle results/models/petal_model.pickle \
results/tables/model_accuracy.csv \
results/tables/sepal_confusion_matrix.csv results/tables/petal_confusion_matrix.csv \
results/tables/c_values_tested.csv &: \
		data/processed/iris_train.csv data/processed/iris_test.csv \
		scripts/04_fit_evaluate_models.py src/fit_evaluate_models.py
	uv run python scripts/04_fit_evaluate_models.py \
		--training-data data/processed/iris_train.csv \
		--test-data data/processed/iris_test.csv \
		--model-to results/models \
		--table-to results/tables


# 5. Render the report. It depends on the .qmd and on every file it reads or
# shows, so it is rendered again whenever any of them changes.
analysis/predict-iris-classification.html: analysis/predict-iris-classification.qmd \
		analysis/img/iris_species.png \
		data/processed/iris_clean.csv \
		results/tables/train_summary.csv \
		results/figures/species_scatter_plots.png \
		results/tables/model_accuracy.csv \
		results/tables/sepal_confusion_matrix.csv \
		results/tables/petal_confusion_matrix.csv \
		results/tables/c_values_tested.csv
	uv run quarto render analysis/predict-iris-classification.qmd


# 6. Publish the report: copy it to docs/index.html, which GitHub Pages serves.
# .nojekyll tells GitHub Pages to serve the files as they are.
# Commit and push docs/ after this step.
publish: docs/index.html

docs/index.html: analysis/predict-iris-classification.html
	mkdir -p docs
	cp analysis/predict-iris-classification.html docs/index.html
	touch docs/.nojekyll


# Delete every file the pipeline made, so `make all` starts from scratch.
# Keeps docs/ (GitHub Pages serves the report from it, and the next
# `make all` replaces it) and the .gitkeep files that keep the empty
# data folders in Git.
clean:
	find data/raw data/processed -type f ! -name .gitkeep -delete
	rm -rf results
	rm -f analysis/predict-iris-classification.html


# Run the tests in tests/. `python -m` lets Python find the src/ folder.
test:
	uv run python -m pytest
