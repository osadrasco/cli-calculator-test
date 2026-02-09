import subprocess
import sys

import pytest


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "cli_calculator_test.cli", *args],
        text=True,
        capture_output=True,
    )


@pytest.mark.parametrize(
    ("argv", "expected"),
    [
        (("add", "1", "2"), "3.0"),
        (("subtract", "5", "3"), "2.0"),
        (("multiply", "2", "4"), "8.0"),
        (("divide", "8", "2"), "4.0"),
    ],
)
def test_cli_happy_path(argv: tuple[str, ...], expected: str) -> None:
    proc = _run_cli(*argv)
    assert proc.returncode == 0
    assert proc.stderr == ""
    assert proc.stdout.strip() == expected


def test_cli_division_by_zero() -> None:
    proc = _run_cli("divide", "1", "0")
    assert proc.returncode == 1
    assert proc.stdout == ""
    assert "division by zero" in proc.stderr


def test_cli_invalid_number_is_usage_error() -> None:
    proc = _run_cli("add", "a", "2")
    assert proc.returncode == 2
    assert proc.stdout == ""
    assert "invalid float value" in proc.stderr


def test_cli_missing_args_is_usage_error() -> None:
    proc = _run_cli("add", "1")
    assert proc.returncode == 2
    assert proc.stdout == ""
    assert "the following arguments are required: b" in proc.stderr
