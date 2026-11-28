"""Script to generate assembly test files."""


def gen_test(filename: str, v1: list, v2: list) -> None:
    """Generate an assembly file for the UVM."""
    lines = []
    for i, val in enumerate(v1):
        lines.append(f"LOAD {val} 0")
        lines.append(f"WRITE {100 + i} 0")
    for i, val in enumerate(v2):
        lines.append(f"LOAD {val} 0")
        lines.append(f"WRITE {200 + i} 0")
    for i in range(len(v1)):
        lines.append(f"LOAD {200 + i} 2")
        lines.append("READ 2 3")
        lines.append(f"LE {200 + i} {100 + i} 3")

    with open(filename, 'w') as f:
        f.write("\n".join(lines) + "\n")


def main() -> None:
    """Generate three test cases."""
    gen_test(
        "tests/test1.asm",
        list(range(1, 9)),
        list(range(8, 0, -1))
    )
    gen_test(
        "tests/test2.asm",
        [10, 20, 30, 40, 50, 60, 70, 80],
        [50, 40, 30, 20, 10, 60, 70, 80]
    )
    gen_test("tests/test3.asm", [5] * 8, [5] * 8)


if __name__ == "__main__":
    main()