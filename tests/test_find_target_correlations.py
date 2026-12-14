import pandas as pd
import pytest

from src.find_target_correlations import find_target_correlations


@pytest.fixture
def data():
    # x is large only for class a, y is large only for class c (and exactly
    # "is class c" rescaled, so it is more correlated than x),
    # z goes up and down regardless of the class
    return pd.DataFrame(
        {
            "x": [5.0, 5.1, 1.0, 1.2, 0.9, 1.1],
            "y": [1.0, 1.0, 1.0, 1.0, 9.0, 9.0],
            "z": [1.0, -1.0, 1.0, -1.0, 1.0, -1.0],
        }
    )


@pytest.fixture
def target():
    return pd.Series(["a", "a", "b", "b", "c", "c"])


# Normal cases


def test_finds_features_correlated_with_a_class(data, target):
    result = find_target_correlations(data, target, 0.9)
    assert list(result.columns) == ["feature", "class", "correlation"]
    assert set(zip(result["feature"], result["class"])) == {("x", "a"), ("y", "c")}
    assert (result["correlation"] > 0.9).all()


def test_negative_correlation_counts(data, target):
    # x gets smaller only for class a, so it is negatively correlated with it
    data["x"] = -data["x"]
    result = find_target_correlations(data, target, 0.9)
    assert ("x", "a") in set(zip(result["feature"], result["class"]))


def test_sorted_from_highest_correlation(data, target):
    result = find_target_correlations(data, target, 0.9)
    # class a is checked first, but y and c have the highest correlation
    assert result.loc[0, ["feature", "class"]].tolist() == ["y", "c"]
    assert result["correlation"].is_monotonic_decreasing


def test_does_not_change_the_inputs(data, target):
    data_before, target_before = data.copy(), target.copy()
    find_target_correlations(data, target, 0.9)
    pd.testing.assert_frame_equal(data, data_before)
    pd.testing.assert_series_equal(target, target_before)


def test_rows_matched_by_position_not_index(data, target):
    # a target with a different index (e.g. from another data frame) must
    # still be matched to data row by row
    shuffled_index = target.set_axis([10, 11, 12, 13, 14, 15])
    expected = find_target_correlations(data, target, 0.9)
    result = find_target_correlations(data, shuffled_index, 0.9)
    pd.testing.assert_frame_equal(result, expected)


# Edge cases


def test_threshold_is_not_included():
    # q is exactly "is class v", so its correlation with v is exactly 1
    data = pd.DataFrame({"q": [0.0, 0.0, 1.0, 1.0]})
    target = pd.Series(["u", "u", "v", "v"])
    assert find_target_correlations(data, target, 1).empty
    assert len(find_target_correlations(data, target, 0.99)) == 2


def test_no_pairs_returns_empty_data_frame(data, target):
    result = find_target_correlations(data[["z"]], target, 0.5)
    assert result.empty
    assert list(result.columns) == ["feature", "class", "correlation"]


def test_two_classes_report_the_feature_for_both():
    # with two classes, "is u" is the opposite of "is v",
    # so a feature has the same correlation with both
    data = pd.DataFrame({"q": [1.0, 1.1, 5.0, 5.2]})
    target = pd.Series(["u", "u", "v", "v"])
    result = find_target_correlations(data, target, 0.9)
    assert set(result["class"]) == {"u", "v"}
    assert result["correlation"].iloc[0] == pytest.approx(result["correlation"].iloc[1])


def test_constant_feature_is_not_reported(data, target):
    data["constant"] = 3.0
    result = find_target_correlations(data, target, 0.9)
    assert "constant" not in set(result["feature"])


# Errors


def test_not_a_data_frame_raises_error(target):
    with pytest.raises(TypeError, match="DataFrame"):
        find_target_correlations([[1, 2], [3, 4]], target, 0.9)


def test_non_numeric_column_raises_error(data, target):
    data["colour"] = ["red", "blue", "red", "blue", "red", "blue"]
    with pytest.raises(TypeError, match="colour"):
        find_target_correlations(data, target, 0.9)


def test_target_not_a_series_raises_error(data):
    with pytest.raises(TypeError, match="Series"):
        find_target_correlations(data, ["a", "a", "b", "b", "c", "c"], 0.9)


def test_target_wrong_length_raises_error(data, target):
    with pytest.raises(ValueError, match="one value per row"):
        find_target_correlations(data, target[:4], 0.9)


def test_one_class_raises_error(data):
    with pytest.raises(ValueError, match="at least two classes"):
        find_target_correlations(data, pd.Series(["a"] * 6), 0.9)


@pytest.mark.parametrize("threshold", [-0.1, 1.5])
def test_threshold_out_of_range_raises_error(data, target, threshold):
    with pytest.raises(ValueError, match="between 0 and 1"):
        find_target_correlations(data, target, threshold)