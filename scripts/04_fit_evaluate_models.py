"""Fit the sepal and petal models, and evaluate them on the test data.

Usage (from the root of the repository):
    uv run python scripts/04_fit_evaluate_models.py \
        --training-data data/processed/iris_train.csv \
        --test-data data/processed/iris_test.csv \
        --model-to results/models \
        --table-to results/tables
"""

import os
import pickle
import sys

import click
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.preprocessing import StandardScaler

# let Python find the src folder, one level up from this script
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.fit_evaluate_models import fit_species_model


@click.command()
@click.option(
    "--training-data",
    type=str,
    required=True,
    help="Path to the training data, e.g. data/processed/iris_train.csv.",
)
@click.option(
    "--test-data",
    type=str,
    required=True,
    help="Path to the test data, e.g. data/processed/iris_test.csv.",
)
@click.option(
    "--model-to",
    type=str,
    required=True,
    help="Folder to save the fitted models, e.g. results/models.",
)
@click.option(
    "--table-to",
    type=str,
    required=True,
    help="Folder to save the result tables, e.g. results/tables.",
)
def main(training_data, test_data, model_to, table_to):
    os.makedirs(model_to, exist_ok=True)
    os.makedirs(table_to, exist_ok=True)

    iris_train = pd.read_csv(training_data)
    iris_test = pd.read_csv(test_data)

    # separate the features (X) from the target (y), for both sets
    X_train = iris_train.drop(columns="species")
    y_train = iris_train["species"]
    X_test = iris_test.drop(columns="species")
    y_test = iris_test["species"]

    # the two feature groups to compare
    sepal_features = ["sepal_length_cm", "sepal_width_cm"]
    petal_features = ["petal_length_cm", "petal_width_cm"]

    # create one preprocessor per feature group: select that group's columns and scale them
    def make_preprocessor(features):
        return make_column_transformer(
            (StandardScaler(), features),
            remainder="drop",
            verbose_feature_names_out=False,  # keep the original column names
        )

    sepal_preprocessor = make_preprocessor(sepal_features)
    petal_preprocessor = make_preprocessor(petal_features)

    # define search space for tuning C, and specify cross-validation fold count
    param_grid = {"logisticregression__C": [0.001, 0.01, 0.1, 1, 10, 100, 1000]}

    # save the C values tried, so the report can list them in its Methods section
    pd.DataFrame({"C": param_grid["logisticregression__C"]}).to_csv(
        os.path.join(table_to, "c_values_tested.csv"), index=False)

    cv_folds = 5  # the folds are not shuffled, so no seed is needed

    # function to tune and fit the model, given a feature group's preprocessor move to src/fit_evaluate_models.py

    # fit one tuned model per feature group
    sepal_model = fit_species_model(sepal_preprocessor, X_train, y_train, param_grid, cv_folds)
    petal_model = fit_species_model(petal_preprocessor, X_train, y_train, param_grid, cv_folds)

    with open(os.path.join(model_to, "sepal_model.pickle"), "wb") as f:
        pickle.dump(sepal_model.best_estimator_, f)
    with open(os.path.join(model_to, "petal_model.pickle"), "wb") as f:
        pickle.dump(petal_model.best_estimator_, f)

    species_order = ["setosa", "versicolor", "virginica"]

    models = {
        "Sepal measurements": sepal_model,
        "Petal measurements": petal_model,
    }

    results = []
    confusion_matrices = {}

    for name, model in models.items():
        predictions = model.predict(X_test)

        results.append(
            {
                "Feature set": name,
                "Best C": model.best_params_["logisticregression__C"],
                "Mean CV accuracy": model.best_score_,
                "Test accuracy": accuracy_score(y_test, predictions),
            }
        )

        matrix = confusion_matrix(
            y_test,
            predictions,
            labels=species_order,
        )

        confusion_matrices[name] = pd.DataFrame(
            matrix,
            index=[f"Actual {species}" for species in species_order],
            columns=[f"Predicted {species}" for species in species_order],
        )

    results_df = pd.DataFrame(results).round(3)

    results_df.to_csv(os.path.join(table_to, "model_accuracy.csv"), index=False)
    confusion_matrices["Sepal measurements"].to_csv(
        os.path.join(table_to, "sepal_confusion_matrix.csv")
    )
    confusion_matrices["Petal measurements"].to_csv(
        os.path.join(table_to, "petal_confusion_matrix.csv")
    )


if __name__ == "__main__":
    main()
