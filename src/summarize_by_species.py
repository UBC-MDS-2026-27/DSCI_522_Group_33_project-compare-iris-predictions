"""Summarize Iris measurements by species."""

import pandas as pd


def summarize_by_species(data, labels=None, group_col="species"):
    """Summarize each measurement by species as "mean (sd)".

    Parameters
    ----------
    data : pandas.DataFrame
        Data with a species column and numeric measurement columns.
    labels : dict, optional
        Maps column names to display names, e.g.
        {"petal_length_cm": "Petal length (cm)"}. Columns not listed
        keep their names.
    group_col : str, default "species"
        Name of the column to group by.

    Returns
    -------
    pandas.DataFrame
        One row per species (index named "Species"). Each measurement
        column holds "mean (sd)" rounded to 2 decimals, plus a
        "Number of flowers" column.

    Raises
    ------
    TypeError
        If data is not a pandas DataFrame.
    ValueError
        If group_col is not a column of data, or data is empty.
    """
    pass