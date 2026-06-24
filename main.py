#!/usr/bin/env python3
"""ATE Test Runner Simulator — command-line entry point."""

import argparse
import sys
from pathlib import Path

from src.loader import load_tests
from src.reporter import build_summary, print_report, write_csv_report
from src.runner import run_tests

DEFAULT_TEST_FILE = Path("data/sample_tests.json")
DEFAULT_REPORT_FILE = Path("reports/test_report.csv")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Simulate ATE test execution from a JSON test definition file."
    )
    parser.add_argument(
        "--input",
        "-i",
        type=Path,
        default=DEFAULT_TEST_FILE,
        help=f"Path to JSON test definitions (default: {DEFAULT_TEST_FILE})",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        default=DEFAULT_REPORT_FILE,
        help=f"Path for CSV report output (default: {DEFAULT_REPORT_FILE})",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    try:
        tests = load_tests(args.input)
        results = run_tests(tests)
        summary = build_summary(results)

        print_report(results, summary)
        report_path = write_csv_report(results, args.output)
        print(f"CSV report written to: {report_path}")

        return 0 if summary.failed == 0 else 1

    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
