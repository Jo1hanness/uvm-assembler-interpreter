"""Command-line interface for CSV assembly."""

import argparse
import sys
from pathlib import Path

from .assembler import AssemblyError, assemble


def main() -> int:
    """Assemble CSV to binary and optionally print intermediate fields."""
    parser = argparse.ArgumentParser(description="Assembler for educational VM")
    parser.add_argument("source", help="CSV source program")
    parser.add_argument("output", help="binary output file")
    parser.add_argument(
        "--test-mode", action="store_true", help="print fields and bytes"
    )
    args = parser.parse_args()
    try:
        source = Path(args.source).read_text(encoding="utf-8")
        instructions, machine_code = assemble(source)
        Path(args.output).write_bytes(machine_code)
    except (OSError, AssemblyError) as error:
        print(f"Ошибка ассемблера: {error}", file=sys.stderr)
        return 2
    print(f"Ассемблировано команд: {len(instructions)}")
    if args.test_mode:
        for item, offset in zip(instructions, range(0, len(machine_code), 4)):
            encoded = machine_code[offset : offset + 4]
            formatted = ", ".join(f"0x{byte:02X}" for byte in encoded)
            fields = ", ".join(
                f"{key}={value}" for key, value in item.fields().items()
            )
            print(f"{fields} -> {formatted}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
