import pandas as pd
import pytest

from src.summarize_by_species import summarize_by_species


@pytest.fixture
def toy_data():
    return pd.DataFrame(
        {
            "species": ["setosa", "setosa", "virginica", "virginica"],
            "petal_length_cm": [1.0, 2.0, 5.0, 7.0],
        }
    )


# normal case: mean and sd are formatted as "mean (sd)"
def test_mean_and_sd_format(toy_data):
    result = summarize_by_species(toy_data)
    assert result.loc["setosa", "petal_length_cm"] == "1.50 (0.71)"
    assert result.loc["virginica", "petal_length_cm"] == "6.00 (1.41)"


# normal case: labels rename columns, counts and index name are correct
def test_labels_and_counts(toy_data):
    result = summarize_by_species(
        toy_data, labels={"petal_length_cm": "Petal length (cm)"}
    )
    assert "Petal length (cm)" in result.columns
    assert result.index.name == "Species"
    assert result["Number of flowers"].tolist() == [2, 2]


# edge case: one flower per species, so the sd cannot be computed
def test_one_flower_per_species():
    data = pd.DataFrame({"species": ["setosa"], "petal_length_cm": [1.4]})
    result = summarize_by_species(data)
    assert result.loc["setosa", "petal_length_cm"] == "1.40 (nan)"
    assert result.loc["setosa", "Number of flowers"] == 1


# error case: input is not a DataFrame
def test_not_dataframe_raises():
    with pytest.raises(TypeError):
        summarize_by_species([1, 2, 3])


# error case: species column is missing
def test_missing_species_column_raises():
    with pytest.raises(ValueError):
        summarize_by_species(pd.DataFrame({"petal_length_cm": [1.0]}))


# error case: empty data
def test_empty_data_raises():
    with pytest.raises(ValueError):
        summarize_by_species(
            pd.DataFrame({"species": [], "petal_length_cm": []})
        )