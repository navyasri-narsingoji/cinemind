import csv
import pytest

from cinemind.corrupt_data import corrupt_dataset


def test_corrupt_dataset(tmp_path):
    input_file = tmp_path / "ratings.csv"
    output_file = tmp_path / "ratings_corrupted.csv"

    with input_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["userId", "movieId", "rating", "timestamp"])
        writer.writerow(["1", "5", "4.0", "964982703"])
        writer.writerow(["2", "10", "3.5", "964982224"])

    corrupt_dataset(input_file, output_file)

    with output_file.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert rows[0]["movieId"] == "abc"
    assert rows[1]["movieId"] == "10"


def test_corrupt_dataset_without_header(tmp_path):
    input_file = tmp_path / "empty.csv"
    output_file = tmp_path / "corrupted.csv"

    input_file.write_text("")

    with pytest.raises(ValueError, match="CSV file has no header"):
        corrupt_dataset(input_file, output_file)
