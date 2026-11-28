"""Instruction Set Architecture for the UVM."""

OP_LOAD_CONST = 26
OP_READ_MEM = 14
OP_WRITE_MEM = 25
OP_LE = 18

INSTRUCTION_SIZE = 5
MASK_5 = 0x1F
MASK_4 = 0xF
MASK_14 = 0x3FFF
MASK_17 = 0x1FFFF
BYTE_ORDER = 'little'


def encode_load_const(constant: int, address: int) -> bytes:
    """Encode a load constant instruction."""
    val = (OP_LOAD_CONST & MASK_5) | \
          ((constant & MASK_17) << 5) | \
          ((address & MASK_4) << 22)
    return val.to_bytes(INSTRUCTION_SIZE, BYTE_ORDER)


def encode_read_mem(src_reg: int, dest_reg: int) -> bytes:
    """Encode a read from memory instruction."""
    val = (OP_READ_MEM & MASK_5) | \
          ((src_reg & MASK_4) << 5) | \
          ((dest_reg & MASK_4) << 9)
    return val.to_bytes(INSTRUCTION_SIZE, BYTE_ORDER)


def encode_write_mem(dest_addr: int, src_reg: int) -> bytes:
    """Encode a write to memory instruction."""
    val = (OP_WRITE_MEM & MASK_5) | \
          ((dest_addr & MASK_14) << 5) | \
          ((src_reg & MASK_4) << 19)
    return val.to_bytes(INSTRUCTION_SIZE, BYTE_ORDER)


def encode_le(dest_addr: int, op1_addr: int, op2_reg: int) -> bytes:
    """Encode a binary operation <= instruction."""
    val = (OP_LE & MASK_5) | \
          ((dest_addr & MASK_14) << 5) | \
          ((op1_addr & MASK_14) << 19) | \
          ((op2_reg & MASK_4) << 33)
    return val.to_bytes(INSTRUCTION_SIZE, BYTE_ORDER)