"""The One-Sentence Debugging Rule - make.fun entry.

Writes the one-sentence debugging rule to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Deterministic, stdlib only,
no network, no clock.
"""

import os

ENTRY = (
    "When a bug only appears on one machine, stop reading the code "
    "and diff the environments first \u2014 same image, same versions, "
    "same config; drift hides where the code looks clean."
)


def main():
    line = ENTRY
    if not line or line != line.strip():
        raise SystemExit("entry must be non-blank with no leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    MAX_LEN = 200  # bounty cap: entry must be 1-200 characters
    if not 1 <= len(line) <= MAX_LEN:
        raise SystemExit("entry must be 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise SystemExit("written entry.txt does not match the gated line")


if __name__ == "__main__":
    main()
