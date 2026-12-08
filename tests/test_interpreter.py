"""Check the interpreter's load, store, and array-copy commands."""

import unittest
from pathlib import Path

from uvm.assembler import assemble
from uvm.interpreter import execute


ROOT = Path(__file__).resolve().parents[1]


class MemoryTests(unittest.TestCase):
    """Verify program execution with separate code and data memory."""

    def test_copy_array_copies_nine_values(self):
        source = (ROOT / "examples" / "copy_array.csv").read_text()
        code = assemble(source)[1]
        machine = execute(code)
        actual = [machine.data.get(address, 0) for address in range(300, 309)]
        self.assertEqual(actual, list(range(1, 10)))

    def test_code_and_data_memories_are_separate(self):
        source = (ROOT / "examples" / "copy_array.csv").read_text()
        code = assemble(source)[1]
        machine = execute(code)
        self.assertEqual(len(code), machine.steps * 4)
        self.assertNotIn(0, machine.data)


if __name__ == "__main__":
    unittest.main()
