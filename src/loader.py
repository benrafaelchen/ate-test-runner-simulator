import json
from pathlib import Path
from typing import Any

from src.models import REQUIRED_TEST_FIELDS, TestDefinition


def _parse_float(value: Any, field_name: str, test_id: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(
            f"Test '{test_id}': field '{field_name}' must be a number, got {type(value).__name__}."
        )
    return float(value)


def _parse_test(raw: Any, index: int) -> TestDefinition:
    if not isinstance(raw, dict):
        raise ValueError(f"Test at index {index} must be a JSON object.")

    missing = [field for field in REQUIRED_TEST_FIELDS if field not in raw]
    if missing:
        raise ValueError(
            f"Test at index {index} is missing required field(s): {', '.join(missing)}."
        )

    test_id = str(raw["test_id"])
    name = str(raw["name"])
    category = str(raw["category"])
    unit = str(raw["unit"])

    expected_min = _parse_float(raw["expected_min"], "expected_min", test_id)
    expected_max = _parse_float(raw["expected_max"], "expected_max", test_id)
    measured_value = _parse_float(raw["measured_value"], "measured_value", test_id)

    if expected_min > expected_max:
        raise ValueError(
            f"Test '{test_id}': expected_min ({expected_min}) cannot be greater than "
            f"expected_max ({expected_max})."
        )

    return TestDefinition(
        test_id=test_id,
        name=name,
        category=category,
        expected_min=expected_min,
        expected_max=expected_max,
        measured_value=measured_value,
        unit=unit,
    )


def load_tests(file_path: str | Path) -> list[TestDefinition]:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Test definition file not found: {path}")

    if not path.is_file():
        raise ValueError(f"Expected a file, but found a directory: {path}")

    try:
        raw_content = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise OSError(f"Unable to read test definition file: {path}") from exc

    try:
        payload = json.loads(raw_content)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in '{path}': {exc.msg} (line {exc.lineno}).") from exc

    if not isinstance(payload, dict):
        raise ValueError("Test definition file root must be a JSON object.")

    if "tests" not in payload:
        raise ValueError("Test definition file is missing required key: 'tests'.")

    tests_raw = payload["tests"]
    if not isinstance(tests_raw, list):
        raise ValueError("'tests' must be a JSON array.")

    if not tests_raw:
        raise ValueError("'tests' array is empty.")

    return [_parse_test(raw_test, index) for index, raw_test in enumerate(tests_raw)]
