#!/usr/bin/env python3
"""Sum the squares of the even integers in the input.

Grader mode: read the single ``<id>.in`` file from the input directory
(``MAKEFUN_INPUT_DIR``, default ``/input``) and write the answer to
``<id>.out`` in the output directory (``MAKEFUN_OUTPUT_DIR``, default
``/output``).  When no such input file exists, read integers from
standard input and write the answer to standard output instead.

Integers may be negative, zero, or arbitrarily large (the brief allows
up to 1,000 digits each); Python's exact integers keep every square
and the total precise.  Empty input yields 0.
"""

import os
import sys


def even_square_sum(data: bytes) -> int:
    """Return the sum of squares of the even integers in ``data``."""
    total = 0
    # Cache squares of long tokens only: repeated huge values are then
    # squared once, while the common small-integer path stays lean.
    cache: dict[bytes, int] = {}
    for token in data.split():
        # ASCII digits alternate even/odd code points ('0' is 48), so
        # the last byte's low bit is exactly the integer's parity.
        # This skips int() entirely for every odd integer.
        if token[-1] & 1:
            continue
        if len(token) > 18:
            square = cache.get(token)
            if square is None:
                value = int(token)
                square = value * value
                cache[token] = square
            total += square
        else:
            value = int(token)
            total += value * value
    return total


def main() -> None:
    # Answers within the stated bounds fit the default limit, but lift
    # it so still larger inputs parse and print exactly.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)

    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names: list[str] = []
    try:
        names = sorted(
            name for name in os.listdir(input_dir) if name.endswith(".in")
        )
    except OSError:
        names = []

    if names:
        os.makedirs(output_dir, exist_ok=True)
        for name in names:
            with open(os.path.join(input_dir, name), "rb") as handle:
                data = handle.read()
            answer = f"{even_square_sum(data)}\n"
            out_name = name[: -len(".in")] + ".out"
            with open(
                os.path.join(output_dir, out_name), "w", encoding="ascii"
            ) as handle:
                handle.write(answer)
        return

    data = sys.stdin.buffer.read()
    sys.stdout.write(f"{even_square_sum(data)}\n")


if __name__ == "__main__":
    main()
