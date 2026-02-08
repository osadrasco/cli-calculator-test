from __future__ import annotations

import argparse
import sys
from typing import Callable, Sequence

from . import core


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cli-calculator")
    subparsers = parser.add_subparsers(dest="command", required=True)

    def add_command(name: str, func: Callable[[float, float], float]) -> None:
        sub = subparsers.add_parser(name)
        sub.add_argument("a", type=float)
        sub.add_argument("b", type=float)
        sub.set_defaults(_func=func)

    add_command("add", core.add)
    add_command("subtract", core.subtract)
    add_command("multiply", core.multiply)
    add_command("divide", core.divide)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    func: Callable[[float, float], float] = args._func

    try:
        result = func(args.a, args.b)
    except ZeroDivisionError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    print(str(result))
    return 0
