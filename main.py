#!/usr/bin/env python3
"""Entry for u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.

Prints the one-line useless-invention pitch to stdout and also writes it
to /output/entry.txt (the gate's expected location), falling back to
./output/entry.txt when /output is not writable.
Deterministic, stdlib only: no network, clock, or randomness.
"""

import os
import sys

# Entry text: 146 characters, single line, spoken to the investor.
ENTRY = (
    "Investors, meet the NapAlarm: an alarm clock that waits until you "
    "finally fall asleep, then wakes you up to congratulate you on "
    "getting some rest."
)


def resolve_output_path() -> str:
    """Return the path the entry file should be written to.

    $MAKEFUN_OUTPUT wins when set. Otherwise prefer /output/entry.txt,
    falling back to ./output/entry.txt when /output is not writable.
    """
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-test")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry has stray whitespace")
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # Read the file back and confirm it matches before printing anything.
    with open(path, encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise RuntimeError("read-back verification failed")
    sys.stdout.write(ENTRY)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
