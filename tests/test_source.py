"""Stage 1 CSV assembler tests."""

import unittest

from uvm.assembler import AssemblyError, assemble


class SourceTests(unittest.TestCase):
    """Cover encoding and malformed source rows."""

    def test_constant_bytes(self):
        _, code = assemble("operation,b,c\nLOAD_CONST,633,14\n")
        self.assertEqual(code, bytes.fromhex("2D 4F 00 0E"))

    def test_invalid_rows(self):
        for row in ("LOAD,1", ",,,1", "LOAD,16,1", "STORE,x,1", "BAD,1,1"):
            with self.subTest(row=row), self.assertRaises(AssemblyError):
                assemble("operation,b,c\n" + row)
