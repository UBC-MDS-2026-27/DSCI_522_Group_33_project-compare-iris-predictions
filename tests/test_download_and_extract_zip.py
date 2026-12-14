"""Tests for src/download_and_extract_zip.py.

The tests never go online: `fake_download` replaces `requests.get` with a
function that returns a zip file we build in memory, so they always give
the same result and run without internet.

Run them from the root of the repository with:
    uv run python -m pytest
"""

import io
import os
import zipfile

import pytest
import requests

from src.download_and_extract_zip import download_and_extract_zip

# --- Test data -------------------------------------------------------------


def make_zip(files):
    """Return the bytes of a zip file holding `files` ({name: text})."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as zip_file:
        for name, text in files.items():
            zip_file.writestr(name, text)
    return buffer.getvalue()


one_file_zip = make_zip({"iris.data": "5.1,3.5,1.4,0.2,Iris-setosa\n"})

iris_like_zip = make_zip(
    {
        "Index": "Index of iris\n",
        "bezdekIris.data": "5.1,3.5,1.4,0.2,Iris-setosa\n",
        "iris.data": "5.1,3.5,1.4,0.2,Iris-setosa\n",
        "iris.names": "1. Title: Iris Plants Database\n",
    }
)

empty_zip = make_zip({})

not_a_zip = b"<html>This is a web page, not a zip file</html>"

URL = "https://example.com/data/iris.zip"


class FakeResponse:
    """Stands in for the object `requests.get` returns."""

    def __init__(self, content, status_code=200):
        self.content = content
        self.status_code = status_code

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"{self.status_code} Error")


@pytest.fixture
def fake_download(monkeypatch):
    """Make `requests.get` return the given content instead of going online."""

    def use(content, status_code=200):
        monkeypatch.setattr(
            requests, "get", lambda url, **kwargs: FakeResponse(content, status_code)
        )

    return use


# --- Normal cases ----------------------------------------------------------


def test_extracts_one_file(tmp_path, fake_download):
    fake_download(one_file_zip)
    result = download_and_extract_zip(URL, str(tmp_path))

    assert result == ["iris.data"]
    assert (tmp_path / "iris.data").read_text() == "5.1,3.5,1.4,0.2,Iris-setosa\n"
    # the zip itself is kept, named after the end of the URL
    assert (tmp_path / "iris.zip").read_bytes() == one_file_zip


def test_extracts_several_files(tmp_path, fake_download):
    fake_download(iris_like_zip)
    result = download_and_extract_zip(URL, str(tmp_path))

    assert result == ["Index", "bezdekIris.data", "iris.data", "iris.names"]
    for name in result:
        assert (tmp_path / name).is_file()


# --- Edge cases ------------------------------------------------------------


def test_empty_zip_extracts_nothing(tmp_path, fake_download):
    fake_download(empty_zip)
    result = download_and_extract_zip(URL, str(tmp_path))

    assert result == []
    assert sorted(os.listdir(tmp_path)) == ["iris.zip"]


def test_creates_missing_folder(tmp_path, fake_download):
    fake_download(one_file_zip)
    write_to = tmp_path / "data" / "raw"  # does not exist yet
    download_and_extract_zip(URL, str(write_to))

    assert (write_to / "iris.data").is_file()


# --- Error cases -----------------------------------------------------------


def test_url_not_a_string(tmp_path):
    with pytest.raises(TypeError, match="`url` should be a string"):
        download_and_extract_zip(123, str(tmp_path))


def test_write_to_not_a_string():
    with pytest.raises(TypeError, match="`write_to` should be a string"):
        download_and_extract_zip(URL, 123)


def test_url_not_ending_in_zip(tmp_path):
    with pytest.raises(ValueError, match="should end in .zip"):
        download_and_extract_zip("https://example.com/data/iris.csv", str(tmp_path))


def test_download_fails(tmp_path, fake_download):
    fake_download(b"", status_code=404)
    with pytest.raises(requests.HTTPError):
        download_and_extract_zip(URL, str(tmp_path))


def test_downloaded_file_not_a_zip(tmp_path, fake_download):
    fake_download(not_a_zip)
    with pytest.raises(ValueError, match="is not a zip file"):
        download_and_extract_zip(URL, str(tmp_path))
    # nothing is saved when the download is not a zip file
    assert os.listdir(tmp_path) == []
