"""Execution tests for memory operations and cyclic shifts."""

import unittest
from pathlib import Path

from uvm.assembler import assemble
from uvm.interpreter import execute

ROOT = Path(__file__).resolve().parents[1]


def load_example(name):
    """Read and assemble an example CSV program."""
    source = (ROOT / "examples" / name).read_text(encoding="utf-8")
    return assemble(source)[1]


class InterpreterTests(unittest.TestCase):
    """Check the copy task, ROL, and the final length-nine task."""

    def test_copy_array_copies_nine_values(self):
        machine = execute(load_example("copy_array.csv"))
        actual = [machine.data.get(address, 0) for address in range(300, 309)]
        self.assertEqual(actual, list(range(1, 10)))

    def test_rol_demo_writes_results_back(self):
        machine = execute(load_example("rol_demo.csv"))
        actual = [machine.data.get(address, 0) for address in range(400, 403)]
        self.assertEqual(actual, [10, 272, 0x80020000])

    def test_variant_task_rotates_first_vector_into_second(self):
        machine = execute(load_example("vector_rol.csv"))
        expected = [2, 8, 24, 64, 160, 384, 896, 2048, 4608]
        actual = [machine.data.get(address, 0) for address in range(200, 209)]
        self.assertEqual(actual, expected)

    def test_code_and_data_memories_are_separate(self):
        code = load_example("copy_array.csv")
        machine = execute(code)
        self.assertEqual(len(code), machine.steps * 4)
        self.assertNotIn(0, machine.data)


if __name__ == "__main__":
    unittest.main()
