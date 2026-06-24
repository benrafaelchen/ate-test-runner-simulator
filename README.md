# ATE Test Runner Simulator

A small Python command-line project that simulates **Automatic Test Equipment (ATE)** checks on an electronic card or hardware unit. It loads test definitions from JSON, evaluates each measurement against expected limits, and produces a clear pass/fail report.

## What is ATE?

**Automatic Test Equipment (ATE)** is specialized hardware and software used in manufacturing and validation to test electronic assemblies—boards, modules, and subsystems—quickly and repeatably. Typical ATE systems:

- Apply power and stimulus to a unit under test (UUT)
- Measure voltage, current, temperature, and signal integrity
- Verify communication links and calibration parameters
- Record results for traceability and quality control

Real ATE platforms (e.g. Teradyne, Keysight, NI PXI-based systems) combine instruments, fixtures, and test programs. This project focuses on the **software side**: parsing test definitions, applying pass/fail logic, and reporting results—the same patterns used in production test engineering.

## What This Simulator Does

1. Loads test definitions from a JSON file
2. Compares each `measured_value` against `expected_min` and `expected_max`
3. Marks each test as **PASS** or **FAIL**
4. Prints a formatted report to the terminal
5. Writes a CSV report to `reports/test_report.csv`
6. Shows summary statistics: total, passed, failed, and pass rate

Supported test categories in the sample data include voltage, current, temperature, connectivity, communication, and calibration checks.

## Project Structure

```
ate-test-runner-simulator/
├── main.py                 # CLI entry point
├── src/
│   ├── loader.py           # JSON loading and validation
│   ├── models.py           # Data models
│   ├── reporter.py         # Terminal and CSV reporting
│   └── runner.py           # Pass/fail evaluation
├── data/
│   └── sample_tests.json   # Example test definitions
├── reports/
│   └── test_report.csv     # Generated after each run
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- No third-party packages (standard library only)

## How to Run

From the project root:

```bash
python main.py
```

Use a custom input file or output path:

```bash
python main.py --input data/sample_tests.json --output reports/test_report.csv
```

Short flags:

```bash
python main.py -i data/sample_tests.json -o reports/test_report.csv
```

Exit codes:

- `0` — all tests passed
- `1` — one or more tests failed
- `2` — configuration or input error (missing file, invalid JSON, etc.)

## Example Output

```
========================================================================
ATE TEST RUNNER SIMULATOR — TEST REPORT
========================================================================
ID           Name                         Category       Result      Value
------------------------------------------------------------------------
VOLT-001     3.3V Rail Voltage            voltage        PASS     3.310 V
VOLT-002     5.0V Rail Voltage            voltage        FAIL     5.220 V
CURR-001     Idle Supply Current          current        PASS     0.180 A
TEMP-001     Board Temperature            temperature    PASS    42.300 C
CONN-001     JTAG Connectivity            connectivity   PASS     1.000 bool
COMM-001     Ethernet Ping Latency        communication  PASS     2.400 ms
CAL-001      ADC Calibration Offset       calibration    PASS     0.012 V
CAL-002      DAC Calibration Gain         calibration    FAIL     1.040 ratio
------------------------------------------------------------------------
Total tests : 8
Passed      : 6
Failed      : 2
Pass rate   : 75.0%
========================================================================

CSV report written to: reports/test_report.csv
```

## JSON Test Format

Each test in the `tests` array must include:

| Field            | Description                          |
|------------------|--------------------------------------|
| `test_id`        | Unique identifier                    |
| `name`           | Human-readable test name             |
| `category`       | e.g. voltage, current, temperature |
| `expected_min`   | Lower acceptable limit             |
| `expected_max`   | Upper acceptable limit             |
| `measured_value` | Simulated measurement              |
| `unit`           | Unit of measure                      |

Example:

```json
{
  "test_id": "VOLT-001",
  "name": "3.3V Rail Voltage",
  "category": "voltage",
  "expected_min": 3.2,
  "expected_max": 3.4,
  "measured_value": 3.31,
  "unit": "V"
}
```

## Why This Project Matters for ATE / Hardware-Software Testing

This simulator demonstrates skills that transfer directly to real test engineering roles:

- **Structured test data** — separating limits, measurements, and metadata (as in production test sequences)
- **Deterministic pass/fail logic** — the core of any ATE test program
- **Reporting and traceability** — terminal logs and CSV exports mirror factory data collection
- **Input validation** — catching bad configs early, before they reach the test floor
- **Modular design** — loader, runner, and reporter map to how ATE software is often organized

It is intentionally small and honest: no fake instrument drivers, no web UI, no exaggerated claims. It shows how software orchestrates hardware tests—a foundation for roles in ATE development, hardware validation, and manufacturing test.

## License

Portfolio / educational use.
