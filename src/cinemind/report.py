from pathlib import Path


def write_malformed_report(malformed_rows: list[dict]) -> None:
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    report_path = reports_dir / "malformed_rows.txt"

    with report_path.open("w", encoding="utf-8") as file:
        for row in malformed_rows:
            file.write(f"File: {row['file']}\n")
            file.write(f"Row: {row['row']}\n")
            file.write(f"Reason: {row['reason']}\n")
            file.write("Data:\n")
            file.write(f"{row['data']}\n")
            file.write("-" * 40 + "\n")


def write_error_report(
    filename: str,
    row_number: int,
    row: dict,
    error: Exception,
) -> None:
    report_path = Path(filename)

    with report_path.open("w", encoding="utf-8") as file:
        file.write(f"Row {row_number}\n")
        file.write(f"Error: {error}\n")
        file.write(f"Data: {row}\n")
