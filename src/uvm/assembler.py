"""CSV assembler and encoder for the four instructions in variant 15."""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass

from .spec import LAYOUTS, MAX_REGISTER, WORD_BYTES


class AssemblyError(ValueError):
    """An invalid source row or an operand outside its encoded range."""


@dataclass(frozen=True)
class Instruction:
    """Decoded source instruction using fields B and C."""

    operation: str
    b: int
    c: int

    def fields(self) -> dict[str, int | str]:
        """Return the specification-style field representation."""
        layout = LAYOUTS[self.operation]
        return {"A": layout.opcode, "B": self.b, "C": self.c}


def _check_operand(value: int, width: int, name: str) -> None:
    """Raise a readable error if a field does not fit its bit width."""
    if value < 0 or value >= (1 << width):
        message = f"{name}={value}: поле шириной {width} бит"
        raise AssemblyError(message)


def _check_register(value: int, name: str) -> None:
    """Check the four-bit register address used in this variant."""
    if value < 0 or value > MAX_REGISTER:
        raise AssemblyError(f"регистр {name}={value}: вне 0..{MAX_REGISTER}")


def encode(instruction: Instruction) -> bytes:
    """Encode one instruction as a four-byte little-endian word."""
    try:
        layout = LAYOUTS[instruction.operation]
    except KeyError as error:
        raise AssemblyError(
            f"неизвестная команда: {instruction.operation}"
        ) from error
    if layout.b_is_register:
        _check_register(instruction.b, "B")
    if layout.c_is_register:
        _check_register(instruction.c, "C")
    _check_operand(instruction.b, layout.b_bits, "B")
    _check_operand(instruction.c, layout.c_bits, "C")
    b_shift = 5
    c_shift = b_shift + layout.b_bits
    word = (
        layout.opcode | (instruction.b << b_shift) | (instruction.c << c_shift)
    )
    return word.to_bytes(WORD_BYTES, byteorder="little")


def _parse_row(row: dict, line_number: int) -> Instruction:
    """Validate and decode a nonempty CSV row."""
    if None in row.values():
        raise AssemblyError(f"{line_number}: ожидалось 3 столбца")
    operation = row["operation"].strip().upper()
    if operation not in LAYOUTS:
        raise AssemblyError(
            f"{line_number}: неизвестная команда {operation!r}"
        )
    try:
        b_value = int(row["b"].strip(), 0)
        c_value = int(row["c"].strip(), 0)
    except ValueError as error:
        raise AssemblyError(
            f"{line_number}: операнды должны быть целыми"
        ) from error
    instruction = Instruction(operation, b_value, c_value)
    try:
        encode(instruction)
    except AssemblyError as error:
        message = f"{line_number}: {error}"
        raise AssemblyError(message) from error
    return instruction


def parse_source(source: str) -> list[Instruction]:
    """Parse CSV rows with the header ``operation,b,c``."""
    reader = csv.DictReader(io.StringIO(source))
    expected = ["operation", "b", "c"]
    if reader.fieldnames != expected:
        raise AssemblyError(f"ожидается заголовок {','.join(expected)}")
    instructions = []
    for line_number, row in enumerate(reader, start=2):
        if None in row:
            raise AssemblyError(f"{line_number}: ожидалось 3 столбца")
        if all(
            value is None or not value.strip() for value in row.values()
        ):
            continue
        instructions.append(_parse_row(row, line_number))
    if not instructions:
        raise AssemblyError("нет команд")
    return instructions


def assemble(source: str) -> tuple[list[Instruction], bytes]:
    """Parse a CSV program and return its IR and machine code."""
    instructions = parse_source(source)
    return instructions, b"".join(encode(item) for item in instructions)
