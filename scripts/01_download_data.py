"""Download the zipped Iris data from a URL and extract it.

Usage (from the root of the repository):
    uv run python scripts/01_download_data.py \
        --url https://archive.ics.uci.edu/static/public/53/iris.zip \
        --write-to data/raw
"""

import os
import zipfile

import click
import requests


@click.command()
@click.option("--url", type=str, required=True, help="URL of the zipped data.")
@click.option(
    "--write-to",
    type=str,
    required=True,
    help="Folder to save the zip and its extracted files, e.g. data/raw.",
)
def main(url, write_to):
    os.makedirs(write_to, exist_ok=True)

    request = requests.get(url)
    request.raise_for_status()  # stop with an error if the download failed

    zip_path = os.path.join(write_to, "iris.zip")
    with open(zip_path, "wb") as f:
        f.write(request.content)

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(write_to)


if __name__ == "__main__":
    main()
