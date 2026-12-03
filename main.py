#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan - make.fun entry (Akun 1, @walta-exchange).

Writes one seven-day desk-break plan for office workers to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` when the variable
is unset). Standard library only, no network, no input files.
"""

import os

ENTRY = (
    "Five minutes a day, no equipment. Stand, breathe, reset \u2014 one small routine per workday.\n"
    "Day 1, 9:30 \u2014 Neck: ear to shoulder, hold 15 sec each side, twice; chin tucks x10.\n"
    "Day 2, 11:00 \u2014 Eyes: look 20 feet away for 20 sec, 3 times; slow blinks x10; palm eyes 30 sec.\n"
    "Day 3, 13:00 \u2014 Shoulders: roll back x10; shrug, hold 5 sec x5; chest stretch 20 sec each side.\n"
    "Day 4, 15:00 \u2014 Back: seated twist, hold 20 sec each side; hands on hips, gentle arch 5 sec x5.\n"
    "Day 5, 10:00 \u2014 Wrists: circles x10 each way; prayer stretch 15 sec x2; spread fingers x10.\n"
    "Day 6, 14:00 \u2014 Posture: wall angels x10, slow; sit tall, squeeze shoulder blades 5 sec x8.\n"
    "Day 7, 16:30 \u2014 Breath: in 4 sec, out 6 sec, x6; reach overhead 10 sec; walk 2 minutes.\n"
    "Move slowly, never bounce or force a stretch. Stop if anything hurts."
)


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit("entry must be 1-1000 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
