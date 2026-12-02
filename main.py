"""Late Again: Funniest One-Line Excuse -- entry writer.

Writes exactly one line to the grading output path: a one-line excuse
for being late, built around a revolving door instead of the alarm,
the traffic, or the dog. No trailing newline is written.
"""

import os

ENTRY = "I got stuck in the revolving door for three rotations before security realized I wasn't a delivery."

MAX_CHARS = 159


def check_entry(text):
    """Refuse anything that cannot pass the bounty gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-159 characters")
    text.encode("utf-8")
    return text


def output_path():
    """Grading sandbox target, overridable for a local test run."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def write_entry():
    line = check_entry(ENTRY)
    target = output_path()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(line.encode("utf-8"))
    return target


def main():
    target = write_entry()
    print("wrote %d bytes to %s" % (len(ENTRY.encode("utf-8")), target))


if __name__ == "__main__":
    main()
