import pandas as pd

# The structure of this function and its docstring is adapted from the
# template function find_correlated_pairs:
# https://github.com/UBC-MDS/DSCI_522_project-template-breast-cancer-predictor/blob/3.0.0/src/find_correlated_pairs.py

def find_target_correlations(data, target, threshold):
    """Find the features that have a correlation with any class of the target
    above the given threshold.

    The target is categorical, so it is compared one class at a time: for each
    class, the target becomes 1 for that class and 0 for the others, and each
    feature is correlated with it. 
    
    Uses the absolute value of the Pearson correlation, so a strong negative 
    correlation counts too. Each feature and class pair is listed once. 
    A constant feature has no correlation and is never reported.

    Parameters
    ----------
    data : pandas.DataFrame
        The data, with only the features.
    target : pandas.Series
        The class of each row of `data`, in the same order.
    threshold : float
        Report the pairs with an absolute correlation above this value,
        between 0 and 1.

    Returns
    -------
    pandas.DataFrame
        One row per feature and class pair, with the columns "feature", "class" 
        and "correlation" (the absolute correlation), from the highest correlation 
        to the lowest. It has no rows if no pair is above the threshold.

    Raises
    ------
    TypeError
        If `data` is not a pandas DataFrame, or has a column that is not numeric,
        of if `target` is not a pandas Series.
    ValueError
        If `target` does not have one value per row of `data`, has fewer than two
        classes, or if `threshold` is not between 0 and 1.
        

    Examples
    --------
    >>> data = pd.DataFrame({"a": [1, 1, 5, 5, 5, 5]})
    >>> target = pd.Series(["x", "x", "y", "y", "z", "z"])
    >>> find_target_correlations(data, target, 0.9)
      feature class  correlation
    0       a     x          1.0
    """
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame.")
    non_numeric = data.select_dtypes(exclude="number").columns
    if len(non_numeric) > 0:
        raise TypeError(f"These columns are not numeric: {', '.join(non_numeric)}")
    if not isinstance(target, pd.Series):
        raise TypeError("target must be a pandas Series.")
    if len(target) != len(data):
        raise ValueError("target must have one value per row of data.")
    if target.nunique() < 2:
        raise ValueError("target must have at least two classes.")
    if not 0 <= threshold <= 1:
        raise ValueError("threshold must be between 0 and 1.")

    pairs = []
    for target_class in target.unique():
        # 1 for this class and 0 for the others, matched to data by position
        is_class = pd.Series(
            (target == target_class).to_numpy().astype(int), index=data.index
        )
        correlations = data.corrwith(is_class).abs()
        pairs += [
            (feature, target_class, correlation)
            for feature, correlation in correlations.items()
            if correlation > threshold
        ]
    return (
        pd.DataFrame(pairs, columns=["feature", "class", "correlation"])
        .sort_values("correlation", ascending=False)
        .reset_index(drop=True)
    )