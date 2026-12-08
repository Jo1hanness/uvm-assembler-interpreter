"""Instruction layouts for configuration management practical work 3."""

from dataclasses import dataclass

WORD_BYTES = 4
WORD_BITS = WORD_BYTES * 8
OPCODE_BITS = 5
OPCODE_MASK = (1 << OPCODE_BITS) - 1
ROTATION_BITS = WORD_BITS
ROTATION_MASK = (1 << ROTATION_BITS) - 1
MAX_REGISTER = 15
MAX_INSTRUCTIONS = 1_000_000


@dataclass(frozen=True)
class Layout:
    """Bit widths of the opcode and the two operands."""

    opcode: int
    b_bits: int
    c_bits: int
    b_is_register: bool
    c_is_register: bool
    name: str


LAYOUTS = {
    "LOAD_CONST": Layout(13, 19, 4, False, True, "Загрузка константы"),
    "LOAD": Layout(4, 4, 21, True, False, "Чтение из памяти"),
    "STORE": Layout(29, 4, 4, True, True, "Запись в память"),
    "ROL": Layout(1, 4, 21, True, False, "Побитовый циклический сдвиг влево"),
}
BY_OPCODE = {layout.opcode: (name, layout) for name, layout in LAYOUTS.items()}
