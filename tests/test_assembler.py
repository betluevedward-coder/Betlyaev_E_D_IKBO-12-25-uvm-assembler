"""Tests for the assembler."""

from src.assembler import parse_line, assemble_program
from src.isa import OP_LOAD_CONST, OP_READ_MEM, OP_WRITE_MEM, OP_LE

EXPECTED_ARG1 = 570
EXPECTED_ARG2 = 4
EXPECTED_READ_ARG1 = 9
EXPECTED_READ_ARG2 = 0
EXPECTED_WRITE_ARG1 = 437
EXPECTED_WRITE_ARG2 = 7
EXPECTED_LE_ARG1 = 209
EXPECTED_LE_ARG2 = 214
EXPECTED_LE_ARG3 = 0

EXPECTED_LOAD_BYTES = bytes([0x5A, 0x47, 0x00, 0x01, 0x00])
EXPECTED_READ_BYTES = bytes([0x2E, 0x01, 0x00, 0x00, 0x00])
EXPECTED_WRITE_BYTES = bytes([0xB9, 0x36, 0x38, 0x00, 0x00])
EXPECTED_LE_BYTES = bytes([0x32, 0x1A, 0xB0, 0x06, 0x00])


def test_parse_load() -> None:
    """Test parsing of LOAD instruction."""
    line = "LOAD 570 4"
    parsed = parse_line(line)
    assert parsed is not None
    assert parsed['op'] == OP_LOAD_CONST
    assert parsed['args'] == [EXPECTED_ARG1, EXPECTED_ARG2]


def test_assemble_load() -> None:
    """Test assembling of LOAD instruction."""
    instr = {'op': OP_LOAD_CONST, 'args': [EXPECTED_ARG1, EXPECTED_ARG2]}
    binary = assemble_program([instr])
    assert binary == EXPECTED_LOAD_BYTES


def test_assemble_read() -> None:
    """Test assembling of READ instruction."""
    instr = {
        'op': OP_READ_MEM,
        'args': [EXPECTED_READ_ARG1, EXPECTED_READ_ARG2]
    }
    binary = assemble_program([instr])
    assert binary == EXPECTED_READ_BYTES


def test_assemble_write() -> None:
    """Test assembling of WRITE instruction."""
    instr = {
        'op': OP_WRITE_MEM,
        'args': [EXPECTED_WRITE_ARG1, EXPECTED_WRITE_ARG2]
    }
    binary = assemble_program([instr])
    assert binary == EXPECTED_WRITE_BYTES


def test_assemble_le() -> None:
    """Test assembling of LE instruction."""
    instr = {
        'op': OP_LE,
        'args': [EXPECTED_LE_ARG1, EXPECTED_LE_ARG2, EXPECTED_LE_ARG3]
    }
    binary = assemble_program([instr])
    assert binary == EXPECTED_LE_BYTES