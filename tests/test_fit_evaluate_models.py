
import pandas as pd
import pytest
from sklearn.compose import make_column_transformer
from sklearn.model_selection import GridSearchCV
from sklearn.preprocessing import StandardScaler
from src.fit_evaluate_models import fit_species_model


@pytest.fixture
def training_data():
    X_train = pd.DataFrame({
        "sepal_length_cm": [5.1, 4.7, 5.3, 5.9, 6.4, 6.1, 7.1, 6.7, 7.4],
        "sepal_width_cm":  [3.5, 3.2, 3.7, 2.8, 3.0, 2.9, 3.2, 3.1, 3.3],
        "petal_length_cm": [1.4, 1.2, 1.6, 4.1, 4.5, 4.3, 5.8, 5.6, 6.0],
        "petal_width_cm":  [0.2, 0.1, 0.3, 1.3, 1.5, 1.4, 2.2, 2.0, 2.3]
    })
    y_train = pd.Series(["setosa"] * 3 + ["versicolor"] * 3 + ["virginica"] * 3)
    return X_train, y_train


# Normal cases

def test_fit_sepal_model(training_data):
    X_train, y_train = training_data

    preprocessor = make_column_transformer((StandardScaler(), ["sepal_length_cm", "sepal_width_cm"]),
        remainder="drop", verbose_feature_names_out=False)
    param_grid = {"logisticregression__C": [0.1, 1, 10, 100]}
    model = fit_species_model(preprocessor, X_train, y_train, param_grid, cv_folds=3)

    assert isinstance(model, GridSearchCV)
    assert model.best_params_["logisticregression__C"] in [0.1, 1, 10, 100]
    assert 0 <= model.best_score_ <= 1


def test_fit_petal_model(training_data):
    X_train, y_train = training_data

    preprocessor = make_column_transformer((StandardScaler(), ["petal_length_cm", "petal_width_cm"]),
        remainder="drop", verbose_feature_names_out=False)

    param_grid = {"logisticregression__C": [0.1, 1, 10, 100]}

    model = fit_species_model(preprocessor, X_train, y_train, param_grid, cv_folds=3)

    predictions = model.predict(X_train)

    assert len(predictions) == len(y_train)
    assert set(predictions) == set(y_train)
    assert (predictions == y_train).all()


# Edge cases

def test_single_parameter_value(training_data):
    X_train, y_train = training_data

    preprocessor = make_column_transformer((StandardScaler(), ["petal_length_cm", "petal_width_cm"]), remainder="drop")

    param_grid = {"logisticregression__C": [1]}

    model = fit_species_model(preprocessor, X_train, y_train, param_grid, cv_folds=3)

    assert model.best_params_["logisticregression__C"] == 1
    assert len(model.cv_results_["params"]) == 1


# Errors

def test_mismatched_training_data(training_data):
    X_train, y_train = training_data

    preprocessor = make_column_transformer((StandardScaler(), ["petal_length_cm", "petal_width_cm"]), remainder="drop")

    param_grid = {"logisticregression__C": [1]}

    with pytest.raises(ValueError):
        fit_species_model(preprocessor, X_train, y_train.iloc[:-1], param_grid, cv_folds=3)
