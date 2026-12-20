"""Write one out-of-office auto-reply line to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 200 characters that
is not only white space, and an AI comedy judge then compares the
lines head to head.  So this program keeps exactly one line, checks
it against the gate before writing, and writes it with no trailing
newline games: the file content is the line itself.

The line leans on the oldest office truth there is: an urgent
matter does not need the person who left, it needs the person who
stayed.  Naming guilt as a third unreachable channel gives the
reader the laugh before the practical advice lands.
"""

from pathlib import Path

# The entry: a single auto-reply line, well under the 200 cap.
LINE = (
    "I'm out of office until Monday and unreachable by email, phone, "
    "or guilt. For urgent matters, please contact someone who made "
    "the rookie mistake of staying."
)

# The gate's limits, mirrored here so a bad edit fails loudly at
# build time instead of silently scoring zero on the server.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if line != line.strip():
        raise ValueError("entry must not carry outer white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows "
                         f"{MIN_CHARS}-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    line.encode("utf-8")  # raises if it cannot be UTF-8
    return line


def main() -> None:
    """Validate the line and write it to /output/entry.txt."""
    text = validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
