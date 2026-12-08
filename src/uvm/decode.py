"""Decode machine words into instruction records."""

from .assembler import AssemblyError, Instruction
from .spec import BY_OPCODE, OPCODE_MASK, WORD_BYTES


def decode(data: bytes, offset: int) -> tuple[Instruction, int]:
    """Decode one word at a byte offset and return the next offset."""
    if offset + WORD_BYTES > len(data):
        message = f"неполная команда: смещение {offset}"
        raise AssemblyError(message)
    word = int.from_bytes(
        data[offset : offset + WORD_BYTES], byteorder="little"
    )
    opcode = word & OPCODE_MASK
    try:
        operation, layout = BY_OPCODE[opcode]
    except KeyError as error:
        message = f"неизвестный код {opcode}: смещение {offset}"
        raise AssemblyError(message) from error
    b_shift = 5
    c_shift = b_shift + layout.b_bits
    b_value = (word >> b_shift) & ((1 << layout.b_bits) - 1)
    c_value = (word >> c_shift) & ((1 << layout.c_bits) - 1)
    return Instruction(operation, b_value, c_value), offset + WORD_BYTES
