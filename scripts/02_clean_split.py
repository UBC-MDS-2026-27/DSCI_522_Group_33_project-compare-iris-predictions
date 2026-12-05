"""Clean the raw Iris data, then split it into train and test sets.

Usage (from the root of the repository):
    uv run python scripts/02_clean_split.py \
        --raw-data data/raw/bezdekIris.data \
        --write-to data/processed \
        --seed 522
"""

import os

import click
import pandas as pd
from sklearn.model_selection import train_test_split

FEATURES = [
    "sepal_length_cm",
    "sepal_width_cm",
    "petal_length_cm",
    "petal_width_cm",
]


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
