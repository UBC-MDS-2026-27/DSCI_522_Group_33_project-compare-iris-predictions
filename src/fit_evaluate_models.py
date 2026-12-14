from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV


def fit_species_model(preprocessor, X_train, y_train, param_grid, cv_folds):
    """Tune and fit a logistic regression model using cross-validation.

    The model is fitted inside a pipeline so that preprocessing
    is performed separately within each cv fold.
    The best model is selected based on mean cv accuracy.

    Parameters
    ----------
    preprocessor : sklearn.compose.ColumnTransformer
        The preprocessor that selects and scales the specified features.
    X_train : pandas.DataFrame
        The training features.
    y_train : pandas.Series
        The species labels for the training observations.
    param_grid : dict
        The hyperparameter values to evaluate during grid search.
    cv_folds : int
        The number of cv folds, at least 2.

    Returns
    -------
    sklearn.model_selection.GridSearchCV
        The fitted grid search object containing the best estimator,
        best hyperparameters, and cv results.

    Raises
    ------
    ValueError
        If X_train and y_train have different numbers of observations
        or cv_folds is less than 2.

    Examples
    --------
    >>> model = fit_species_model(sepal_preprocessor, X_train, y_train, {"logisticregression__C": [0.1, 1, 10, 100]}, cv_folds=5)
    >>> model.best_params_
    """
    if len(X_train) != len(y_train):
        raise ValueError("X_train and y_train must have the same length.")
    if cv_folds < 2:
        raise ValueError("cv_folds must be at least 2.")
    pipeline = make_pipeline(preprocessor, LogisticRegression(max_iter=1000))
    search = GridSearchCV(pipeline, param_grid, cv=cv_folds, scoring="accuracy")
    search.fit(X_train, y_train)
    return search