import subprocess
import sys


def run_cli(*args: str):
    return subprocess.run(
        [sys.executable, "-m", "cinemind.cli", *args],
        capture_output=True,
        text=True,
    )


def test_search():
    result = run_cli("search", "Batman")

    assert result.returncode == 0
    assert "Batman" in result.stdout


def test_stats():
    result = run_cli("stats")

    assert result.returncode == 0
    assert "Movies" in result.stdout
    assert "Ratings" in result.stdout


def test_stats_json():
    result = run_cli("stats", "--json")

    assert result.returncode == 0
    assert '"movies": 1000' in result.stdout
    assert '"ratings": 5000' in result.stdout


def test_top():
    result = run_cli("top")

    assert result.returncode == 0
    assert "Showing top movies" in result.stdout


def test_top_with_options():
    result = run_cli(
        "top",
        "--genre",
        "Comedy",
        "-n",
        "5",
        "--json",
    )

    assert result.returncode == 0
    assert "Showing top movies" in result.stdout


def test_validate():
    result = run_cli(
        "validate",
        "data/movies.csv",
    )

    assert result.returncode == 0
    assert "Validating" in result.stdout


def test_invalid_command():
    result = run_cli("not-a-command")

    assert result.returncode != 0
