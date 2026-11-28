"""Tests for the interpreter."""

from src.interpreter import UVM
from src.isa import encode_load_const, encode_write_mem, encode_le

EXPECTED_ADDR = 1
EXPECTED_VAL = 42
MEM_ADDR = 100
LE_ADDR = 200
VAL_10 = 10
VAL_20 = 20
REG_2 = 2
TRUE_VAL = 1


def test_uvm_load_const() -> None:
    """Test load constant instruction execution."""
    uvm = UVM()
    binary = encode_load_const(EXPECTED_VAL, EXPECTED_ADDR)
    uvm.load_program(binary)
    uvm.run()
    assert uvm.data_memory[EXPECTED_ADDR] == EXPECTED_VAL


def test_uvm_write_mem() -> None:
    """Test write to memory instruction execution."""
    uvm = UVM()
    b1 = encode_load_const(EXPECTED_VAL, EXPECTED_ADDR)
    b2 = encode_write_mem(MEM_ADDR, EXPECTED_ADDR)
    uvm.load_program(b1 + b2)
    uvm.run()
    assert uvm.data_memory[MEM_ADDR] == EXPECTED_VAL


def test_uvm_le() -> None:
    """Test binary operation <= execution."""
    uvm = UVM()
    b1 = encode_load_const(VAL_10, EXPECTED_ADDR)
    b2 = encode_load_const(VAL_20, REG_2)
    b3 = encode_write_mem(MEM_ADDR, EXPECTED_ADDR)
    b4 = encode_le(LE_ADDR, MEM_ADDR, REG_2)
    uvm.load_program(b1 + b2 + b3 + b4)
    uvm.run()
    assert uvm.data_memory[LE_ADDR] == TRUE_VAL