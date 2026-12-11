"""Laptop Last Words v2 — one-line joke writer.

Takes the laptop's dying one-liner and drops it into entry.txt
inside the output directory. Plain standard library, no network,
no randomness, and the same bytes every single run.
"""

import os
import sys

LAST_WORDS = "I'm not dead. I'm updating."
MAX_CHARS = 120


def validate(text):
    """Raise if the text is not one clean line of 1-120 characters."""
    problems = []
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append("length must be 1-120")
    if not text.strip():
        problems.append("must not be blank")
    if text != text.strip():
        problems.append("no surrounding whitespace")
    if "\n" in text or "\r" in text:
        problems.append("must be a single line")
    if problems:
        raise ValueError("bad line: " + "; ".join(problems))


def out_dir():
    """Output directory: first argument, then env, then /output."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    validate(LAST_WORDS)
    folder = out_dir()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = LAST_WORDS.encode("utf-8")
    handle = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(handle, 0o644)
        os.write(handle, payload)
    finally:
        os.close(handle)
    # Read-back: the bytes on disk must be exactly the line, or fail.
    with open(target, "rb") as stream:
        stored = stream.read()
    if stored != payload:
        raise ValueError("read-back mismatch")
    validate(stored.decode("utf-8"))


main()
