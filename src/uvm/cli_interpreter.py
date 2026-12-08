"""Command-line interface for interpreting a binary program."""

import argparse
import csv
import sys
from pathlib import Path

from .interpreter import execute


def _parse_range(value: str) -> tuple[int, int]:
    """Parse inclusive ``START:END`` memory dump bounds."""
    try:
        start_text, end_text = value.split(":", maxsplit=1)
        start, end = int(start_text, 0), int(end_text, 0)
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "ожидается диапазон START:END"
        ) from error
    if start < 0 or end < start:
        raise argparse.ArgumentTypeError("границы: start >= 0, end >= start")
    return start, end


def main() -> int:
    """Execute a binary program and write an inclusive CSV memory dump."""
    parser = argparse.ArgumentParser(
        description="Interpreter for educational VM"
    )
    parser.add_argument("program", help="binary program path")
    parser.add_argument("dump", help="CSV memory dump path")
    parser.add_argument(
        "--range", type=_parse_range, required=True, metavar="START:END"
    )
    args = parser.parse_args()
    try:
        machine = execute(Path(args.program).read_bytes())
        with Path(args.dump).open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["address", "value"])
            for address in range(args.range[0], args.range[1] + 1):
                writer.writerow([address, machine.data.get(address, 0)])
    except (OSError, ValueError) as error:
        print("Ошибка:", error, file=sys.stderr)
        return 2
    print(f"Выполнено команд: {machine.steps}")
    print(f"Дамп памяти сохранён: {args.dump}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
