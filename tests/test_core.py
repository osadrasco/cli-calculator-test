import pytest

from cli_calculator_test import core


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (1.0, 2.0, 3.0),
        (-1.0, 2.0, 1.0),
        (1.5, 2.25, 3.75),
    ],
)
def test_add(a: float, b: float, expected: float) -> None:
    assert core.add(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (5.0, 3.0, 2.0),
        (3.0, 5.0, -2.0),
        (1.5, 0.25, 1.25),
    ],
)
def test_subtract(a: float, b: float, expected: float) -> None:
    assert core.subtract(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (2.0, 4.0, 8.0),
        (-2.0, 4.0, -8.0),
        (1.5, 2.0, 3.0),
    ],
)
def test_multiply(a: float, b: float, expected: float) -> None:
    assert core.multiply(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (8.0, 2.0, 4.0),
        (9.0, 4.0, 2.25),
        (-9.0, 3.0, -3.0),
    ],
)
def test_divide(a: float, b: float, expected: float) -> None:
    assert core.divide(a, b) == expected


def test_divide_by_zero_raises_value_error() -> None:
    with pytest.raises(ValueError, match=r"^division by zero$"):
        core.divide(1.0, 0.0)
