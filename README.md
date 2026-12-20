# First-to-Pass Even-Square Sum

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![Rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/qolbyadha14/even-square-sum/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![Reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/qolbyadha14/even-square-sum/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

A Python 3.13 program that reads one line of space-separated integers
from the single file in `/input` and writes the sum of the squares of
the even integers to the matching file in `/output`. Odd integers are
ignored; negative evens square to the same value as their positive
counterparts.

## Method

Integers can run to 1,000 digits, far beyond 64-bit or float precision,
so all arithmetic uses Python's exact big integers. Parity is decided
by the final decimal digit, which gives a cheap prefilter:

- The input is split on whitespace at C speed (`bytes.split()`).
- A token whose last byte is an odd digit is skipped without ever being
  converted — a 1,000-digit odd number costs one byte comparison.
- Only even tokens go through `int()`, are squared exactly, and are
  added to the running total.

The answer is written as a single decimal integer followed by a line
feed. No network, no randomness, no clock: the same input always
produces the same output bytes. With no `/input` file present, the
program reads standard input and writes standard output, so it can be
tried locally with `echo "1 2 3 4" | python3 main.py` (prints `20`).
