from dataclasses import dataclass
from enum import Enum


class TestStatus(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"


REQUIRED_TEST_FIELDS = (
    "test_id",
    "name",
    "category",
    "expected_min",
    "expected_max",
    "measured_value",
    "unit",
)


@dataclass(frozen=True)
class TestDefinition:
    test_id: str
    name: str
    category: str
    expected_min: float
    expected_max: float
    measured_value: float
    unit: str


@dataclass(frozen=True)
class TestResult:
    definition: TestDefinition
    status: TestStatus

    @property
    def test_id(self) -> str:
        return self.definition.test_id

    @property
    def name(self) -> str:
        return self.definition.name
