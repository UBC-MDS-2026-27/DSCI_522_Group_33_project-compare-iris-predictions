"""Download the zipped Iris data from a URL and extract it.

Usage (from the root of the repository):
    uv run python scripts/01_download_data.py \
        --url https://archive.ics.uci.edu/static/public/53/iris.zip \
        --write-to data/raw
"""

import os
import sys

import click

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.download_and_extract_zip import download_and_extract_zip


@click.command()
@click.option("--url", type=str, required=True, help="URL of the zipped data.")
@click.option(
    "--write-to",
    type=str,
    required=True,
    help="Folder to save the zip and its extracted files, e.g. data/raw.",
)
def main(url, write_to):
    download_and_extract_zip(url, write_to)


if __name__ == "__main__":
    main()
