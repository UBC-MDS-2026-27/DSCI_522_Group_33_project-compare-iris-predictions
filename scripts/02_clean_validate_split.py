"""Clean and validate the raw Iris data, then split it into train and test sets.

This script reads the raw data, validates the data with 12 validation checks, cleans
the data, and then writes the split data into a training set and test set. Any failed
check stops the script with an error before any data is written, so a person can 
review the problem.

The checks are numbered following the data validation checklist on:
https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html#data-validation-checklist

The validation checks on this script are adapted from the template script from
https://github.com/UBC-MDS/DSCI_522_project-template-breast-cancer-predictor/blob/2.0.0/scripts/validate_split_data.py

Usage (from the root of the repository):
    uv run python scripts/02_clean_validate_split.py \
        --raw-data data/raw/bezdekIris.data \
        --write-to data/processed \
        --seed 522
"""

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.find_target_correlations import find_target_correlations

import click
import pandas as pd
import pandera.pandas as pa
from sklearn.model_selection import train_test_split

# The (lowest, highest) believable value for each measurement.
# They are the same for all the features since they share the same
# units and measure similar flower characteristics.
VALUE_RANGES = {
    "sepal_length_cm": (0.01, 10),
    "sepal_width_cm": (0.01, 10),
    "petal_length_cm": (0.01, 10),
    "petal_width_cm": (0.01, 10),
}

FEATURES = list(VALUE_RANGES)
COLUMN_NAMES = FEATURES + ["species"]
# the species names as they are written in the raw file
RAW_SPECIES = ["Iris-setosa", "Iris-versicolor", "Iris-virginica"]
# the documented size of the Iris data set: 50 flowers of each of 3 species
EXPECTED_ROWS = 150
# data set is documented as having no missing values
MAX_MISSING = 0
# data contains 1 duplicate;
# duplicate recordings are plausible given measurements to one decimal place
MAX_DUPLICATES = 1
# each class should have at least this proportion of rows
MIN_CLASS_SHARE = 0.25
# check for features overly correlated with the target suggesting data leakage
MAX_TARGET_CORRELATION = 0.95
# check for potentially copied columns, higher than standard as
# iris features are expected to be correlated
MAX_FEATURE_CORRELATION = 0.98


@click.command()
@click.option(
    "--raw-data",
    type=click.Path(exists=True, dir_okay=False), # check path exists & not folder
    required=True,
    help="Path to the raw data, e.g. data/raw/bezdekIris.data.",
)
@click.option(
    "--write-to",
    type=click.Path(file_okay=False), # rejects path to file
    required=True,
    help="Folder to save the processed data, e.g. data/processed.",
)
@click.option(
    "--seed", type=int, required=True, help="Random seed for the split, e.g. 522."
)
def main(raw_data, write_to, seed):
    """
    Validate and clean the raw data, then split it into training and test sets.
    The correlation checks happen after the split to prevent data leakage.
    """

    # check 1: correct file format (a comma-separated .data file with no header)
    if not raw_data.endswith(".data"):
        raise click.ClickException(f"Expected a .data file, but got {raw_data}.")
    try:
        # Completely blank lines (such as those at the end of the file) are
        # skipped. A line of only commas is still read, as an empty row,
        # so check 3 can find it.
        iris = pd.read_csv(raw_data, header=None)
    except (pd.errors.ParserError, pd.errors.EmptyDataError, UnicodeDecodeError) as e:
        raise click.ClickException(f"{raw_data} is not a comma-separated file: {e}")

    # check 2: correct column names
    # The file has no header, so we name the columns ourselves. The names can
    # only be right if there are as many columns as names.
    if iris.shape[1] != len(COLUMN_NAMES):
        raise click.ClickException(
            f"Expected {len(COLUMN_NAMES)} columns, but found {iris.shape[1]}."
        )
    iris.columns = COLUMN_NAMES

    # check 3: no empty observations
    # We stop here, because an empty row would also fail most checks below.
    empty = iris.index[iris.isna().all(axis="columns")]
    if not empty.empty:
        raise click.ClickException(
            "Empty rows found at these row numbers: "
            + ", ".join(str(i + 1) for i in empty)
        )

    # (check 12): correct number of observations - catches rows lost evenly across species,
    # which check 9 (species shares) would not notice
    if len(iris) != EXPECTED_ROWS:
        raise click.ClickException(
            f"Expected {EXPECTED_ROWS} rows, but found {len(iris)}."
        )

    # check 4: missing values not beyond the threshold
    missing_check = pa.Check(
        lambda column: column.isna().mean() <= MAX_MISSING,
        ignore_na=False, # otherwise pandera drops the missing values before counting
        error=f"More than {MAX_MISSING:.0%} missing values found.",
    )

    schema = pa.DataFrameSchema(
        {
            # check 5: correct data types (float for measurements)
            # check 7: no outlier or anomalous values
            **{
                feature: pa.Column(
                    float, [missing_check, pa.Check.between(low, high)], nullable=True
                )
                for feature, (low, high) in VALUE_RANGES.items()
            },
            # check 5: correct data types (str for the species)
            # check 8: correct category levels
            "species": pa.Column(
                str, [missing_check, pa.Check.isin(RAW_SPECIES)], nullable=True
            ),
        },
        # check 6: no more duplicate observations than expected
        checks=pa.Check(
            lambda df: df.duplicated().sum() <= MAX_DUPLICATES,
            error=f"More than {MAX_DUPLICATES} duplicate row(s) found.",
        ),
        # check 2: no columns are missing, extra or in the wrong order
        strict=True,
        ordered=True,
    )

    # lazy=True: run all the checks and report every failure, not only the first
    try:
        schema.validate(iris, lazy=True)
    except pa.errors.SchemaErrors as e:
        failures = e.failure_cases[["column", "check", "failure_case", "index"]]
        raise click.ClickException(
            f"The raw data failed validation:\n{failures.to_string(index=False)}"
        )

    # check 2: column names match the values
    # A sepal or petal is always longer than it is wide in this data. If a
    # width is not smaller than its length, the columns are probably swapped.
    swapped = [
        part
        for part in ["sepal", "petal"]
        if (iris[f"{part}_width_cm"] >= iris[f"{part}_length_cm"]).any()
    ]
    if swapped:
        raise click.ClickException(
            "Expected width < length, but not for these parts "
            f"(are columns swapped?): {', '.join(swapped)}"
        )

    # check 9: target follows the expected distribution
    # (reindex, so a species with no rows at all has a share of 0)
    species_shares = (
        iris["species"].value_counts(normalize=True).reindex(RAW_SPECIES, fill_value=0)
    )
    if species_shares.min() < MIN_CLASS_SHARE:
        raise click.ClickException(
            f"A species has less than {MIN_CLASS_SHARE:.0%} of the rows:\n"
            f"{species_shares.to_string()}"
        )

    # remove the "Iris-" prefix to make figures and tables easier to read
    iris["species"] = iris["species"].str.removeprefix("Iris-")

    # split the data into training (80%) and test (20%) sets
    iris_train, iris_test = train_test_split(
        iris, test_size=0.20, random_state=seed, stratify=iris["species"]
    )

    # The correlation checks use the training data only,
    # so we don't learn anything from the test data.
    # A constant feature has no correlation (NaN), so checks 10 and 11 can't
    # check it. It can't help to predict the species either.
    constant = [f for f in FEATURES if iris_train[f].nunique() == 1]
    if constant:
        raise click.ClickException(
            f"These features have only one value: {', '.join(constant)}"
        )

        # check 10: no anomalous correlations between target and features
    # (each species is compared against the rest; see find_target_correlations)
    anomalous = find_target_correlations(
        iris_train[FEATURES], iris_train["species"], MAX_TARGET_CORRELATION
    )
    if not anomalous.empty:
        raise click.ClickException(
            "Anomalous correlations between the species and these features:\n"
            + anomalous.to_string(index=False)
        )

    # check 11: no anomalous correlations between features
    correlations = iris_train[FEATURES].corr().abs()
    anomalous = []
    for i, first in enumerate(FEATURES):
        for second in FEATURES[i + 1 :]:
            if correlations.loc[first, second] > MAX_FEATURE_CORRELATION:
                anomalous.append(
                    f"{first} and {second}: {correlations.loc[first, second]:.3f}"
                )
    if anomalous:
        raise click.ClickException(
            "Anomalous correlations between these features:\n" + "\n".join(anomalous)
        )

    os.makedirs(write_to, exist_ok=True)
    iris.to_csv(os.path.join(write_to, "iris_clean.csv"), index=False)
    iris_train.to_csv(os.path.join(write_to, "iris_train.csv"), index=False)
    iris_test.to_csv(os.path.join(write_to, "iris_test.csv"), index=False)


if __name__ == "__main__":
    main()
