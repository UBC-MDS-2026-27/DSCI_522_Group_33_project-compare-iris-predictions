"""Make the exploratory table and figure from the Iris training data.

Usage (from the root of the repository):
    uv run python scripts/03_eda.py \
        --training-data data/processed/iris_train.csv \
        --figure-to results/figures \
        --table-to results/tables
"""

import os

import altair as alt
import click
import pandas as pd


@click.command()
@click.option(
    "--training-data",
    type=str,
    required=True,
    help="Path to the training data, e.g. data/processed/iris_train.csv.",
)
@click.option(
    "--figure-to",
    type=str,
    required=True,
    help="Folder to save the figure, e.g. results/figures.",
)
@click.option(
    "--table-to",
    type=str,
    required=True,
    help="Folder to save the table, e.g. results/tables.",
)
def main(training_data, figure_to, table_to):
    os.makedirs(figure_to, exist_ok=True)
    os.makedirs(table_to, exist_ok=True)

    iris_train = pd.read_csv(training_data)

    # summarize each measurement by species (training data only):
    # mean, with standard deviation in brackets
    measurement_labels = {
        "sepal_length_cm": "Sepal length (cm)",
        "sepal_width_cm": "Sepal width (cm)",
        "petal_length_cm": "Petal length (cm)",
        "petal_width_cm": "Petal width (cm)",
    }

    species_groups = iris_train.groupby("species")
    means = species_groups.mean().map("{:.2f}".format)
    sds = species_groups.std().map("{:.2f}".format)

    train_summary = (
        (means + " (" + sds + ")")
        .rename(columns=measurement_labels)
        .assign(**{"Number of flowers": species_groups.size()})
        .rename_axis("Species")
    )
    train_summary.to_csv(os.path.join(table_to, "train_summary.csv"))

    # scatter plot of two measurements in the training data, coloured by species
    def species_scatter(x, y, x_title, y_title, title):
        return (
            alt.Chart(iris_train, title=title)
            .mark_point(
                filled=True,
                size=60,
                opacity=0.6,  # transparency shows overlapping flowers
            )
            .encode(
                x=alt.X(x, type="quantitative", title=x_title).scale(zero=False),
                y=alt.Y(y, type="quantitative", title=y_title).scale(zero=False),
                color=alt.Color("species", type="nominal", title="Species"),
                shape=alt.Shape("species", type="nominal", title="Species"),
                tooltip=["species", x, y],
            )
            .properties(width=450, height=250)
        )

    sepal_plot = species_scatter(
        "sepal_length_cm",
        "sepal_width_cm",
        "Sepal length (cm)",
        "Sepal width (cm)",
        "Sepal measurements",
    )
    petal_plot = species_scatter(
        "petal_length_cm",
        "petal_width_cm",
        "Petal length (cm)",
        "Petal width (cm)",
        "Petal measurements",
    )

    scatter_plots = (
        (sepal_plot & petal_plot)
        .configure_axis(labelFontSize=12, titleFontSize=14)
        .configure_legend(labelFontSize=12, titleFontSize=14)
        .configure_title(fontSize=16)
    )
    scatter_plots.save(
        os.path.join(figure_to, "species_scatter_plots.png"), scale_factor=2
    )


if __name__ == "__main__":
    main()
