import csv
from dataclasses import dataclass
from pathlib import Path

from src.models import TestResult, TestStatus


@dataclass(frozen=True)
class TestSummary:
    total: int
    passed: int
    failed: int

    @property
    def pass_rate(self) -> float:
        if self.total == 0:
            return 0.0
        return (self.passed / self.total) * 100.0


def build_summary(results: list[TestResult]) -> TestSummary:
    passed = sum(1 for result in results if result.status == TestStatus.PASS)
    failed = len(results) - passed
    return TestSummary(total=len(results), passed=passed, failed=failed)


def print_report(results: list[TestResult], summary: TestSummary) -> None:
    print()
    print("=" * 72)
    print("ATE TEST RUNNER SIMULATOR — TEST REPORT")
    print("=" * 72)
    print(f"{'ID':<12} {'Name':<28} {'Category':<14} {'Result':<6} {'Value':>10}")
    print("-" * 72)

    for result in results:
        test = result.definition
        value = f"{test.measured_value:.3f} {test.unit}"
        print(
            f"{test.test_id:<12} {test.name[:28]:<28} {test.category[:14]:<14} "
            f"{result.status.value:<6} {value:>10}"
        )

    print("-" * 72)
    print(f"Total tests : {summary.total}")
    print(f"Passed      : {summary.passed}")
    print(f"Failed      : {summary.failed}")
    print(f"Pass rate   : {summary.pass_rate:.1f}%")
    print("=" * 72)
    print()


def write_csv_report(results: list[TestResult], output_path: str | Path) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "test_id",
        "name",
        "category",
        "expected_min",
        "expected_max",
        "measured_value",
        "unit",
        "status",
    ]

    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()

        for result in results:
            test = result.definition
            writer.writerow(
                {
                    "test_id": test.test_id,
                    "name": test.name,
                    "category": test.category,
                    "expected_min": test.expected_min,
                    "expected_max": test.expected_max,
                    "measured_value": test.measured_value,
                    "unit": test.unit,
                    "status": result.status.value,
                }
            )

    return path
