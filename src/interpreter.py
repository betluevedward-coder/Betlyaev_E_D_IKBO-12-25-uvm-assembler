"""Interpreter for the UVM."""
import sys
import xml.etree.ElementTree as element_tree
from src.isa import (
    OP_LOAD_CONST, OP_READ_MEM, OP_WRITE_MEM, OP_LE,
    INSTRUCTION_SIZE, MASK_5, MASK_4, MASK_14, MASK_17,
    BYTE_ORDER
)

MEMORY_SIZE = 16384
MIN_ARGS = 5
TRUE_VAL = 1
FALSE_VAL = 0


class UVM:
    """Virtual Machine class."""

    def __init__(self) -> None:
        """Initialize the VM with empty memory."""
        self.data_memory = [0] * MEMORY_SIZE
        self.program_memory = [0] * MEMORY_SIZE
        self.pc = 0
        self.program_length = 0

    def load_program(self, binary: bytes) -> None:
        """Load machine code into program memory."""
        self.pc = 0
        for i in range(0, len(binary), INSTRUCTION_SIZE):
            chunk = binary[i:i+INSTRUCTION_SIZE]
            val = int.from_bytes(chunk, BYTE_ORDER)
            self.program_memory[self.pc] = val
            self.pc += 1
        self.program_length = self.pc
        self.pc = 0

    def execute_instruction(self, instr_val: int) -> None:
        """Decode and execute a single instruction."""
        opcode = instr_val & MASK_5
        if opcode == OP_LOAD_CONST:
            val_b = (instr_val >> 5) & MASK_17
            val_c = (instr_val >> 22) & MASK_4
            self.data_memory[val_c] = val_b
        elif opcode == OP_READ_MEM:
            val_b = (instr_val >> 5) & MASK_4
            val_c = (instr_val >> 9) & MASK_4
            addr = self.data_memory[val_b]
            self.data_memory[val_c] = self.data_memory[addr]
        elif opcode == OP_WRITE_MEM:
            val_b = (instr_val >> 5) & MASK_14
            val_c = (instr_val >> 19) & MASK_4
            self.data_memory[val_b] = self.data_memory[val_c]
        elif opcode == OP_LE:
            val_b = (instr_val >> 5) & MASK_14
            val_c = (instr_val >> 19) & MASK_14
            val_d = (instr_val >> 33) & MASK_4
            op1 = self.data_memory[val_c]
            op2 = self.data_memory[val_d]
            res = TRUE_VAL if op1 <= op2 else FALSE_VAL
            self.data_memory[val_b] = res

    def run(self) -> None:
        """Run the program until the end of loaded instructions."""
        while self.pc < self.program_length:
            instr_val = self.program_memory[self.pc]
            self.pc += 1
            self.execute_instruction(instr_val)

    def dump_memory(self, start: int, end: int) -> str:
        """Dump memory to XML string."""
        root = element_tree.Element("memory")
        for i in range(start, end + 1):
            cell = element_tree.SubElement(root, "cell", address=str(i))
            cell.text = str(self.data_memory[i])
        return element_tree.tostring(root, encoding="unicode")


def main() -> None:
    """Main entry point for the interpreter."""
    if len(sys.argv) < MIN_ARGS:
        print("Usage: python -m src.interpreter <bin> <xml> <start> <end>")
        sys.exit(1)
    bin_path = sys.argv[1]
    dump_path = sys.argv[2]
    start = int(sys.argv[3])
    end = int(sys.argv[4])

    uvm = UVM()
    with open(bin_path, 'rb') as f:
        binary = f.read()
    uvm.load_program(binary)
    uvm.run()

    xml_data = uvm.dump_memory(start, end)
    with open(dump_path, 'w') as f:
        f.write(xml_data)