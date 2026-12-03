"""Dependency-free calculator CLI for the container smoke test."""
import argparse
from typing import Optional, Sequence

from .calculator import add, divide


def main(args: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Калькулятор CI/CD")
    parser.add_argument("operation", choices=("add", "divide"))
    parser.add_argument("a", type=int)
    parser.add_argument("b", type=int)
    options = parser.parse_args(args)
    try:
        operation = add if options.operation == "add" else divide
        print(operation(options.a, options.b))
    except ValueError as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
