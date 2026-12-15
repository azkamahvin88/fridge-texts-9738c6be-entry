"""The Fridge Texts at 3AM — one short text from the fridge to its owner.

Writes the entry line to /output/entry.txt (falling back to ./entry.txt
when /output is not writable, e.g. local runs).
"""

import os

LINE = (
    "u up? the cheese you hid from yourself is still here. "
    "i kept your secret — come finish the crime."
)


def validate(line: str) -> str:
    """Enforce the gate: UTF-8, 1-160 characters, one non-blank line."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line.strip() != line or not line.strip():
        raise ValueError("line must not be blank or padded")
    line.encode("utf-8")  # raises if not encodable
    return line


def write_entry(line: str) -> str:
    """Write to /output/entry.txt, falling back to ./entry.txt locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        return target
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        return target


def main() -> None:
    line = validate(LINE)
    target = write_entry(line)
    print(f"{len(line)} chars -> {target}")
    print(line)


if __name__ == "__main__":
    main()
