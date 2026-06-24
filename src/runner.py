from src.models import TestDefinition, TestResult, TestStatus


def evaluate_test(test: TestDefinition) -> TestResult:
    within_limits = test.expected_min <= test.measured_value <= test.expected_max
    status = TestStatus.PASS if within_limits else TestStatus.FAIL
    return TestResult(definition=test, status=status)


def run_tests(tests: list[TestDefinition]) -> list[TestResult]:
    return [evaluate_test(test) for test in tests]
