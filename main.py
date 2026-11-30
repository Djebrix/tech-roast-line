"""One-Line Tech Roast entry for make.fun.

Writes one funny one-line roast of technology to /output/entry.txt.
Deterministic: the same constant line, every run. Stdlib only.
"""

import os

SETUP = "Autocomplete finished my sentence, my email, and my resignation"
PUNCHLINE = "I only typed 'Dear'."

LINE = f"{SETUP} \u2014 {PUNCHLINE}"


def build_line() -> str:
    """Assemble the one-line roast from its setup and punchline."""
    return f"{SETUP} \u2014 {PUNCHLINE}"


MIN_CHARS = 1
MAX_CHARS = 160


def validate_line(line: str) -> None:
    """Enforce the competition's char gate before writing anything."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"entry line is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )


def main() -> None:
    line = build_line()
    validate_line(line)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
