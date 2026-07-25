import argparse
from pathlib import Path

from analyzer import analyze
from io_utils import load_lines


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Analyze a text file and display useful statistics."
    )

    parser.add_argument(
        "file_path",
        type=Path,
        help="Path to the text file."
    )

    return parser


def print_results(result: dict) -> None:
    stats = {
        "Characters": result["characters"],
        "Characters (no spaces)": result["characters_no_spaces"],
        "Words": result["words"],
        "Sentences": result["sentences"],
        "Paragraphs": result["paragraphs"],
        "Unique Words": result["unique_words"],
        "Most Frequent Word": result["most_frequent"][0],
        "Average Word Length": f"{result['average_word_length']:.2f}",
        "Estimated Reading Time (min)": f"{result['reading_time']:.2f}",
    }

    print("\nAnalysis Results")
    print("-" * 50)

    for key, value in stats.items():
        print(f"{key:<32} {value}")


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if not args.file_path.exists():
        parser.error(f"File not found: {args.file_path}")

    try:
        lines = load_lines(args.file_path)
        result = analyze(lines)
    except Exception as exc:
        print(f"Error: {exc}")
        return 1

    print_results(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
