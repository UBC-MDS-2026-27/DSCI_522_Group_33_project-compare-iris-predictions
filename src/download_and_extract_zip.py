import io
import os
import zipfile

import requests


def download_and_extract_zip(url, write_to):
    """
    Download a zip file from a URL and extract its contents into a folder.

    The zip file itself is saved in `write_to` too, under the file name at
    the end of the URL (e.g. iris.zip). `write_to` is created if it does
    not exist.

    Parameters
    ----------
    url : str
        The URL of the zip file. It must end in ".zip".
    write_to : str
        The folder to save the zip file and the extracted files in.

    Returns
    -------
    list of str
        The names of the files extracted from the zip file, in the order
        they appear in it. Empty if the zip file has no files.

    Raises
    ------
    TypeError
        If `url` or `write_to` is not a string.
    ValueError
        If `url` does not end in ".zip", or if the file downloaded from
        `url` is not a zip file.
    requests.HTTPError
        If the download fails (e.g. the URL does not exist).

    Examples
    --------
    >>> download_and_extract_zip(
    ...     "https://archive.ics.uci.edu/static/public/53/iris.zip", "data/raw"
    ... )
    ['Index', 'bezdekIris.data', 'iris.data', 'iris.names']
    """
    if not isinstance(url, str):
        raise TypeError("`url` should be a string")
    if not isinstance(write_to, str):
        raise TypeError("`write_to` should be a string")
    if not url.endswith(".zip"):
        raise ValueError(f"`url` should end in .zip, but it is {url}")

    response = requests.get(url)
    response.raise_for_status()  # stop with an error if the download failed

    # Check it is a zip before saving anything
    if not zipfile.is_zipfile(io.BytesIO(response.content)):
        raise ValueError(f"The file downloaded from {url} is not a zip file")

    os.makedirs(write_to, exist_ok=True)
    zip_path = os.path.join(write_to, os.path.basename(url))
    with open(zip_path, "wb") as f:
        f.write(response.content)

    with zipfile.ZipFile(zip_path, "r") as zip_file:
        zip_file.extractall(write_to)
        return zip_file.namelist()
