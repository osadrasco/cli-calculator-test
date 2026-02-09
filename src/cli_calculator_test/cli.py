from __future__ import annotations

import argparse
import sys
from collections.abc import Callable, Sequence

from cli_calculator_test import core


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="cli-calculator-test",
        description="A small CLI calculator (add/subtract/multiply/divide).",
    )

    subparsers = parser.add_subparsers(dest="operation", required=True)

    for op in ("add", "subtract", "multiply", "divide"):
        op_parser = subparsers.add_parser(op)
        op_parser.add_argument("a", type=float)
        op_parser.add_argument("b", type=float)

    return parser


_OPS: dict[str, Callable[[float, float], float]] = {
    "add": core.add,
    "subtract": core.subtract,
    "multiply": core.multiply,
    "divide": core.divide,
}


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    op = _OPS[args.operation]
    try:
        result = op(args.a, args.b)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
