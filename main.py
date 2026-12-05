"""What Your Rice Cooker Has Been Waiting to Say.

The entry is one line in the voice of the rice cooker itself, written to
``entry.txt`` in the output directory the grader provides
(``MAKEFUN_OUTPUT_DIR``, default ``/output``).

The line, chosen after a 12-candidate local tournament judged on the
published brief (see CANDIDATES.md in the build directory):

    For seven years you've peeked under my lid mid-steam to catch the
    rice lying. It never has. You have.

Why this line: it is a patient machine with a long memory ("For seven
years"), it turns on one small nightly detail only the machine on the
counter would notice (the owner peeking under the lid mid-steam), and it
saves the turn for the last two words — the liar was never the rice.

The program is deterministic by design: a fixed string, no randomness,
no clock, no network, no input files. Every run writes the same bytes.
Standard library only.
"""

import os
from pathlib import Path

# The line: 101 characters, one line, no trailing spaces.
LINE = (
    "For seven years you've peeked under my lid mid-steam "
    "to catch the rice lying. It never has. You have."
)

# The sealed gate accepts 1 to 140 characters of UTF-8 text.
MIN_CHARS = 1
MAX_CHARS = 140


def check_line(line: str) -> None:
    """Refuse to write an invalid entry rather than fail the gate."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, gate needs {MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        # A stray space would still pass the gate but costs a byte in the
        # exact-tie break (smaller text places first), so refuse it here.
        raise ValueError("line must not start or end with whitespace")


def main() -> None:
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
