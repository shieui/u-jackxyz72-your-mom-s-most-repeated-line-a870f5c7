"""Your Mom's Most Repeated Line — make.fun entry.

Writes the one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python stdlib only, deterministic: the same line, byte for byte, on every run.
The line is validated before it is written: 1-200 characters, one line only,
not only whitespace. After writing, the file is read back and must match
byte for byte, or the run fails loudly.
"""

import os
import sys

LINE = "食飯啦！再㩒電話啲餸凍晒，凍晒就唔好食㗎喇！"

MAX_CHARS = 200


def validate(line: str) -> str:
    """Fail loudly unless the line is a valid single-line entry."""
    if not isinstance(line, str):
        raise TypeError("entry line must be text")
    if not line.strip():
        raise ValueError("entry line must not be blank or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry line must not contain control characters")
    if len(line) < 1 or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = line + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(payload)
    with open(path, "rb") as f:
        written = f.read()
    if written != payload.encode("utf-8"):
        raise SystemExit(
            f"read-back mismatch: wrote {len(payload.encode('utf-8'))} bytes, "
            f"read back {len(written)} bytes"
        )


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
