"""Interpreter with separate immutable code and sparse data memory."""

from __future__ import annotations

from dataclasses import dataclass

from .decode import decode
from .spec import MAX_INSTRUCTIONS, ROTATION_BITS, ROTATION_MASK


class ExecutionError(ValueError):
    """An invalid machine state or malformed binary program."""


@dataclass
class Machine:
    """Registers and data memory for one execution."""

    registers: list[int]
    data: dict[int, int]
    steps: int = 0


def _rotate_left(value: int, amount: int) -> int:
    """Rotate a 32-bit word left by ``amount`` bits."""
    shift = amount % ROTATION_BITS
    value &= ROTATION_MASK
    if shift == 0:
        return value
    return (
        (value << shift) | (value >> (ROTATION_BITS - shift))
    ) & ROTATION_MASK


def execute(code: bytes, initial_data: dict[int, int] | None = None) -> Machine:
    """Execute a straight-line program and return its final machine state."""
    if len(code) % 4:
        raise ExecutionError("размер программы не кратен 4 байтам")
    machine = Machine(registers=[0] * 16, data=dict(initial_data or {}))
    pc = 0
    while pc < len(code):
        instruction, pc = decode(code, pc)
        machine.steps += 1
        if machine.steps > MAX_INSTRUCTIONS:
            raise ExecutionError("превышен лимит команд")
        if instruction.operation == "LOAD_CONST":
            machine.registers[instruction.c] = instruction.b
        elif instruction.operation == "LOAD":
            machine.registers[instruction.b] = machine.data.get(
                instruction.c, 0
            )
        elif instruction.operation == "STORE":
            address = machine.registers[instruction.b]
            machine.data[address] = machine.registers[instruction.c]
        elif instruction.operation == "ROL":
            value = machine.registers[instruction.b]
            amount = machine.data.get(instruction.c, 0)
            machine.registers[instruction.b] = _rotate_left(value, amount)
        else:
            raise ExecutionError(f"неподдерживаемая: {instruction.operation}")
    return machine
