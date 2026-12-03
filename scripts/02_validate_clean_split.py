"""Validate and clean the raw Iris data, then split it into train and test sets.

Usage (from the root of the repository):
    uv run python scripts/02_validate_clean_split.py \
        --raw-data data/raw/bezdekIris.data \
        --write-to data/processed \
        --seed 522
"""

import os
from pathlib import Path

import click
import numpy as np
import pandas as pd
import pandera.pandas as pa
from sklearn.model_selection import train_test_split

FEATURES = [
    "sepal_length_cm",
    "sepal_width_cm",
    "petal_length_cm",
    "petal_width_cm",
]
SPECIES = ["Iris-setosa", "Iris-versicolor", "Iris-virginica"]


def feature_column():
    """Numeric feature: float, plausible range, no missing values."""
    return pa.Column(
        float,
        pa.Check.between(0, 10),  # outliers: cm, so 0-10 is generous
    )  # nullable=False by default: no missing values


schema = pa.DataFrameSchema(
    {
        **{col: feature_column() for col in FEATURES},
        "species": pa.Column(
            str,
            [
                pa.Check.isin(SPECIES),  # category levels
                pa.Check(  # target distribution
                    lambda s: (s.value_counts() == 50).all(),
                    error="Expected 50 flowers of each species.",
                ),
            ],
        ),  # nullable=False by default: no missing target values
    },
    strict=True,  # column names: no missing or extra columns
    checks=[
        pa.Check(  # number of rows
            lambda df: len(df) == 150,
            error="Expected 150 rows.",
        ),
        pa.Check(  # empty rows
            lambda df: ~df.isna().all(axis="columns"),
            ignore_na=False,
            error="Empty rows found.",
        ),
        # duplicates: only a warning, because two flowers can have the same
        # measurements, and the corrected data has one repeated row
        pa.Check(
            lambda df: ~df.duplicated(),
            raise_warning=True,
            error="Duplicate rows found.",
        ),
    ],
)


@click.command()
@click.option(
    "--raw-data",
    type=str,
    required=True,
    help="Path to the raw data, e.g. data/raw/bezdekIris.data.",
)
@click.option(
    "--write-to",
    type=str,
    required=True,
    help="Folder to save the processed data, e.g. data/processed.",
)
@click.option(
    "--seed", type=int, required=True, help="Random seed for the split, e.g. 522."
)
def main(raw_data, write_to, seed):
    # file format: the raw file is comma-separated, but named .data
    data_file = Path(raw_data)
    if data_file.suffix != ".data":
        raise ValueError(f"{data_file} is not a .data file.")

    # The raw file has no header row. Naming the columns after reading gives an
    # error if there are too many or too few (names= in read_csv would hide it).
    iris = pd.read_csv(data_file, header=None)
    iris.columns = FEATURES + ["species"]

    schema.validate(iris, lazy=True)  # lazy=True: report ALL failures, then stop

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

    # correlation checks: training data only, after the split (no test leakage)
    def max_feature_target_corr(df):
        dummies = pd.get_dummies(df["species"], dtype=int)  # one 0/1 column per species
        return max(df[FEATURES].corrwith(dummies[c]).abs().max() for c in dummies)

    def max_feature_feature_corr(df):
        corr = df[FEATURES].corr().abs()
        return corr.mask(np.eye(len(corr), dtype=bool)).max().max()

    correlation_schema = pa.DataFrameSchema(
        checks=[
            # error: a near-perfect correlation suggests the feature leaks the target
            pa.Check(
                lambda df: max_feature_target_corr(df) < 0.99,
                error="A feature's correlation with the target is 0.99 or more.",
            ),
            # warning: highly correlated features are redundant, not wrong
            pa.Check(
                lambda df: max_feature_feature_corr(df) < 0.9,
                error="Two features have a correlation of 0.9 or more.",
                raise_warning=True,
            ),
        ]
    )
    correlation_schema.validate(iris_train)

    os.makedirs(write_to, exist_ok=True)
    iris.to_csv(os.path.join(write_to, "iris_clean.csv"), index=False)
    iris_train.to_csv(os.path.join(write_to, "iris_train.csv"), index=False)
    iris_test.to_csv(os.path.join(write_to, "iris_test.csv"), index=False)


if __name__ == "__main__":
    main()
