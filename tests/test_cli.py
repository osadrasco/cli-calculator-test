import pytest

from cli_calculator.cli import main


@pytest.mark.parametrize(
    ("argv", "expected"),
    [
        (["add", "1", "2"], "3.0"),
        (["subtract", "5", "3"], "2.0"),
        (["multiply", "2", "4"], "8.0"),
        (["divide", "8", "2"], "4.0"),
    ],
)
def test_cli_operations(argv: list[str], expected: str, capsys: pytest.CaptureFixture[str]) -> None:
    code = main(argv)
    captured = capsys.readouterr()
    assert code == 0
    assert captured.err == ""
    assert captured.out.strip() == expected


def test_cli_divide_by_zero(capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["divide", "1", "0"])
    captured = capsys.readouterr()
    assert code == 1
    assert captured.out == ""
    assert "division by zero" in captured.err
