"""Assembler for the UVM."""
import sys
from typing import Dict, List, Optional
from src.isa import (
    OP_LOAD_CONST, OP_READ_MEM, OP_WRITE_MEM, OP_LE,
    encode_load_const, encode_read_mem, encode_write_mem, encode_le
)

LOAD_ARGS = 2
READ_ARGS = 2
WRITE_ARGS = 2
LE_ARGS = 3
MIN_ARGS = 3

OPS = {
    'LOAD': (LOAD_ARGS, OP_LOAD_CONST),
    'READ': (READ_ARGS, OP_READ_MEM),
    'WRITE': (WRITE_ARGS, OP_WRITE_MEM),
    'LE': (LE_ARGS, OP_LE),
}


def parse_line(line: str) -> Optional[Dict]:
    """Parse a single line of assembly code."""
    line = line.split(';')[0].strip()
    if not line:
        return None
    parts = line.replace(',', ' ').split()
    mnemonic = parts[0].upper()
    args = [int(x) for x in parts[1:]]

    if mnemonic not in OPS:
        raise ValueError(f"Invalid instruction: {line}")

    expected_len, opcode = OPS[mnemonic]
    if len(args) != expected_len:
        raise ValueError(f"Invalid argument count for {mnemonic}")

    return {'op': opcode, 'args': args}


def assemble_program(instructions: List[Dict]) -> bytes:
    """Translate intermediate representation to machine code."""
    result = bytearray()
    for instr in instructions:
        op = instr['op']
        args = instr['args']
        if op == OP_LOAD_CONST:
            result.extend(encode_load_const(args[0], args[1]))
        elif op == OP_READ_MEM:
            result.extend(encode_read_mem(args[0], args[1]))
        elif op == OP_WRITE_MEM:
            result.extend(encode_write_mem(args[0], args[1]))
        elif op == OP_LE:
            result.extend(encode_le(args[0], args[1], args[2]))
    return bytes(result)


def main() -> None:
    """Main entry point for the assembler."""
    if len(sys.argv) < MIN_ARGS:
        print("Usage: python -m src.assembler <in.asm> <out.bin> [--test]")
        sys.exit(1)
    in_path = sys.argv[1]
    out_path = sys.argv[2]
    test_mode = '--test' in sys.argv

    with open(in_path, 'r') as f:
        lines = f.readlines()

    parsed = [parse_line(line) for line in lines]
    parsed = [p for p in parsed if p]

    binary = assemble_program(parsed)

    with open(out_path, 'wb') as f:
        f.write(binary)

    print(f"Output size: {len(binary)} bytes")

    if test_mode:
        for instr in parsed:
            print(instr)