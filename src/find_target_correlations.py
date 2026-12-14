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
    >>> data = pd.DataFrame(
    ...     {"a": [1.0, 1.2, 5.0, 5.1, 5.3, 4.9], "b": [2.0, 3.0, 1.0, 4.0, 2.0, 3.0]}
    ... )
    >>> target = pd.Series(["x", "x", "y", "y", "z", "z"])
    >>> find_target_correlations(data, target, 0.9)
      feature class  correlation
    0       a     x     0.997458
    """
    raise NotImplementedError