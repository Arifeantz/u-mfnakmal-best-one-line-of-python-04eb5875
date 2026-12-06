"""Best One Line of Python -- 100 doors, 100 passes.

The judged one-liner simulates the classic 100-doors puzzle: 100 doors
start closed, and on pass k every k-th door is toggled. Door d is toggled
once per divisor of d, so it ends open exactly when d has an odd number
of divisors -- which happens only for perfect squares. The surprise is
the output itself: after all 100 passes, only the squares survive.

This program writes exactly that one line (110 characters, no trailing
newline) to /output/entry.txt, where the judge reads it.

Verified output when the line itself is run:
    100 doors, 100 passes: still open [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
"""

import os

ONE_LINER = 'print(f"100 doors, 100 passes: still open {[d for d in range(1,101) if sum(d%k==0 for k in range(1,d+1))%2]}")'


def _validate(line):
    """The line must run as written and pass the competition gate."""
    compile(line, "<entry>", "exec")  # raises SyntaxError if invalid
    if not 1 <= len(line) <= 500 or not line.strip():
        raise ValueError("entry must be 1-500 non-blank characters")


if __name__ == "__main__":
    _validate(ONE_LINER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ONE_LINER)
    # Round-trip check: what the judge reads must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ONE_LINER, "entry.txt does not match the line"
