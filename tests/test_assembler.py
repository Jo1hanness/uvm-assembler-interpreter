"""Assembler and bit-layout tests from the variant specification."""

import unittest

from uvm.assembler import (
    AssemblyError,
    Instruction,
    assemble,
    encode,
    parse_source,
)
from uvm.decode import decode

SPEC_BYTES = [
    bytes([0x2D, 0x4F, 0x00, 0x0E]),
    bytes([0xA4, 0xEA, 0x06, 0x00]),
    bytes([0x5D, 0x03, 0x00, 0x00]),
    bytes([0x21, 0xD0, 0x01, 0x00]),
]


class AssemblerTests(unittest.TestCase):
    """Check parsing, exact bytes, decoding, and invalid input."""

    def test_specification_bytes_match(self):
        source = """operation,b,c
        LOAD_CONST,633,14
        LOAD,5,885
        STORE,10,1
        ROL,1,232
        """
        _, machine_code = assemble(source)
        actual = [machine_code[index : index + 4] for index in range(0, 16, 4)]
        self.assertEqual(actual, SPEC_BYTES)

    def test_all_spec_commands_decode_to_their_fields(self):
        expected = [
            Instruction("LOAD_CONST", 633, 14),
            Instruction("LOAD", 5, 885),
            Instruction("STORE", 10, 1),
            Instruction("ROL", 1, 232),
        ]
        for item, word in zip(expected, SPEC_BYTES):
            decoded, next_offset = decode(word, 0)
            self.assertEqual(decoded, item)
            self.assertEqual(next_offset, 4)

    def test_operands_are_range_checked(self):
        with self.assertRaisesRegex(AssemblyError, "19 бит"):
            encode(Instruction("LOAD_CONST", 1 << 19, 1))

    def test_registers_are_range_checked(self):
        message = "регистр"
        with self.assertRaisesRegex(AssemblyError, message):
            encode(Instruction("LOAD", 16, 100))

    def test_unknown_operations_fail(self):
        message = "неизвестная команда"
        with self.assertRaisesRegex(AssemblyError, message):
            parse_source("operation,b,c\nADD,1,2\n")

    def test_empty_program_fails(self):
        message = "нет команд"
        with self.assertRaisesRegex(AssemblyError, message):
            parse_source("operation,b,c\n")


if __name__ == "__main__":
    unittest.main()
