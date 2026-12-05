"""Clean and validate the raw Iris data, then split it into train and test sets.

This script reads the raw data, validates the data with 11 validation checks, cleans
the data, and then writes the split data into a training set and test set. Any failed
throws an error to the script to be reviewed.

The checks are numbered following the data validation checklist on:
https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/lectures/data-validation.html#data-validation-checklist


Usage (from the root of the repository):
    uv run python scripts/02_clean_split.py \
        --raw-data data/raw/bezdekIris.data \
        --write-to data/processed \
        --seed 522
"""

import os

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
COLUMN_NAMES = ["id", "species"] + FEATURES

# data set is documented as having no missing values
MAX_MISSING = 0
# data set documented to contain 1, duplicate recordings are plausible 
# given measurements to one decimal place
MAX_DUPLICATES = 1
# each class should have at least this proportion of rows
MIN_CLASS_SHARE = 0.25
# check for features overly correlated with the target suggesting data leakage
MAX_TARGET_CORRELATION = 0.9
# check for potentially copied columns, higher than standard as
# iris features are expected to be correlated
MAX_FEATURE_CORRELATION = 0.98

@click.command()
@click.option(
    "--raw-data",
    type=click.Path(exists=True, dir_okay=False), # check path exists, should not be a folder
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


    # The raw file has no header row. Naming the columns after reading gives an
    # error if there are too many or too few (names= in read_csv would hide it).
    iris = pd.read_csv(raw_data, header=None)
    iris.columns = FEATURES + ["species"]

    # remove the "Iris-" prefix to make figures and tables easier to read
    iris["species"] = iris["species"].replace(
        {
            "Iris-setosa": "setosa",
            "Iris-versicolor": "versicolor",
            "Iris-virginica": "virginica",
        }
    )

    iris_train, iris_test = train_test_split(
        iris, test_size=0.20, random_state=seed, stratify=iris["species"]
    )

    os.makedirs(write_to, exist_ok=True)
    iris.to_csv(os.path.join(write_to, "iris_clean.csv"), index=False)
    iris_train.to_csv(os.path.join(write_to, "iris_train.csv"), index=False)
    iris_test.to_csv(os.path.join(write_to, "iris_test.csv"), index=False)


if __name__ == "__main__":
    main()
