import csv
from pathlib import Path


def corrupt_dataset(input_file: Path, output_file: Path) -> None:
    with (
        input_file.open(newline="", encoding="utf-8") as infile,
        output_file.open("w", newline="", encoding="utf-8") as outfile,
    ):
        reader = csv.DictReader(infile)

        if reader.fieldnames is None:
            raise ValueError("CSV file has no header.")

        writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames)

        writer.writeheader()

        for row in reader:
            if row["movieId"] == "5":
                row["movieId"] = "abc"

            writer.writerow(row)


if __name__ == "__main__":  # pragma: no cover
    input_file = Path("data") / "ratings.csv"
    output_file = Path("data") / "ratings_corrupted.csv"

    corrupt_dataset(input_file, output_file)

    print("Corrupted dataset created.")
