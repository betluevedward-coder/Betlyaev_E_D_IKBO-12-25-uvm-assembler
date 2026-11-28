"""Integration tests for UVM."""

from src.interpreter import UVM
from src.assembler import parse_line, assemble_program


def test_full_program() -> None:
    """Test a full assembly program."""
    asm = """
    LOAD 10 0
    WRITE 100 0
    LOAD 20 0
    WRITE 200 0
    LOAD 200 1
    READ 1 2
    LE 200 100 2
    """
    lines = asm.strip().split('\n')
    parsed = [parse_line(line) for line in lines]
    parsed = [p for p in parsed if p]
    binary = assemble_program(parsed)

    uvm = UVM()
    uvm.load_program(binary)
    uvm.run()
    assert uvm.data_memory[200] == 1