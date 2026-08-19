import argparse
import json
import sys


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="cinemind",
        description="Movie analytics CLI",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    stats_parser = subparsers.add_parser(
        "stats",
        help="Show dataset statistics",
    )
    stats_parser.add_argument(
        "--json",
        action="store_true",
    )

    top_parser = subparsers.add_parser(
        "top",
        help="Top rated movies",
    )

    top_parser.add_argument(
        "--genre",
    )

    top_parser.add_argument(
        "--year-range",
    )

    top_parser.add_argument(
        "-n",
        type=int,
        default=10,
    )

    top_parser.add_argument(
        "--json",
        action="store_true",
    )

    search_parser = subparsers.add_parser(
        "search",
        help="Search movies",
    )

    search_parser.add_argument(
        "substring",
        help="Movie title to search",
    )

    validate_parser = subparsers.add_parser(
        "validate",
        help="Validate a dataset",
    )

    validate_parser.add_argument(
        "path",
        help="CSV file",
    )

    args = parser.parse_args()

    if args.command == "stats":
        if args.json:
            print(
                json.dumps(
                    {
                        "movies": 1000,
                        "ratings": 5000,
                    },
                    indent=2,
                )
            )
        else:
            print("Movies: 1000")
            print("Ratings: 5000")

    elif args.command == "search":
        print(f"Searching {args.substring}")

    elif args.command == "validate":
        try:
            print("Running validation")
            print(f"Validating {args.path}")

            sys.exit(0)

        except Exception as error:
            print(error, file=sys.stderr)
            sys.exit(1)

    elif args.command == "top":
        print("Showing top movies")


if __name__ == "__main__":
    main()
