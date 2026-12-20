"""First-to-Pass Even-Square Sum (make.fun).

Reads the single test file the grader places in /input/<id>.in and writes
the sum of the squares of the even integers to /output/<id>.out. When no
/input file exists (local testing), reads standard input and writes
standard output instead.

Integers may have up to 1,000 digits, so all arithmetic uses Python's
exact big integers. Parity is decided by the final decimal digit, so odd
tokens are rejected from their last byte before any int() conversion:
a 1,000-digit odd number is never parsed or squared at all.
"""

import os
import sys

# The stated bounds keep answers under 2,006 digits, well inside the
# default limit; raise it anyway so a slightly out-of-spec case still
# converts instead of crashing.
sys.set_int_max_str_digits(100000)

_EVEN_LAST_BYTE = frozenset(b"02468")


def even_square_sum(data: bytes) -> int:
    """Sum of squares of the even integers in whitespace-separated data."""
    total = 0
    even_last = _EVEN_LAST_BYTE
    for token in data.split():
        # Last-byte parity prefilter: odd tokens (however large) are
        # skipped without conversion; even tokens parse exactly,
        # including a leading minus sign, and square to a non-negative.
        if token[-1] in even_last:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    input_dir = "/input"
    names = []
    if os.path.isdir(input_dir):
        names = sorted(name for name in os.listdir(input_dir)
                       if name.endswith(".in"))
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in names:
            with open(os.path.join(input_dir, name), "rb") as handle:
                answer = even_square_sum(handle.read())
            out_name = name[:-3] + ".out"
            with open(os.path.join("/output", out_name), "wb") as handle:
                handle.write(str(answer).encode("ascii") + b"\n")
    else:
        answer = even_square_sum(sys.stdin.buffer.read())
        sys.stdout.buffer.write(str(answer).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
