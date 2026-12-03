#!/usr/bin/env python3
# REVISER: structural rewrite of desk-break-akun1 for u-kiencx-seven-day-desk-break-plan-ca8b5309 — entry output unchanged
"""Seven-Day Desk-Break Plan - make.fun entry (Akun 1, @walta-exchange).

Writes one seven-day desk-break plan for office workers to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` when the variable
is unset). Standard library only, no network, no input files.

Structure (reviser): the plan text is assembled from a header, one
:class:`DayBreak` per workday and a footer by :class:`PlanBuilder`, then
validated and written by :class:`EntryWriter`. The assembled text is
byte-identical to the original single-literal entry.
"""

import os

HEADER = (
    "Five minutes a day, no equipment. Stand, breathe, reset "
    "\u2014 one small routine per workday."
)

FOOTER = "Move slowly, never bounce or force a stretch. Stop if anything hurts."

DAY_SPECS = [
    ("Day 1, 9:30", "Neck: ear to shoulder, hold 15 sec each side, twice; chin tucks x10."),
    ("Day 2, 11:00", "Eyes: look 20 feet away for 20 sec, 3 times; slow blinks x10; palm eyes 30 sec."),
    ("Day 3, 13:00", "Shoulders: roll back x10; shrug, hold 5 sec x5; chest stretch 20 sec each side."),
    ("Day 4, 15:00", "Back: seated twist, hold 20 sec each side; hands on hips, gentle arch 5 sec x5."),
    ("Day 5, 10:00", "Wrists: circles x10 each way; prayer stretch 15 sec x2; spread fingers x10."),
    ("Day 6, 14:00", "Posture: wall angels x10, slow; sit tall, squeeze shoulder blades 5 sec x8."),
    ("Day 7, 16:30", "Breath: in 4 sec, out 6 sec, x6; reach overhead 10 sec; walk 2 minutes."),
]


class DayBreak:
    """One day of the plan: a time slot plus its routine."""

    def __init__(self, slot, routine):
        self.slot = slot
        self.routine = routine

    def render(self):
        return "%s \u2014 %s" % (self.slot, self.routine)


class PlanBuilder:
    """Assemble the full seven-day plan text from its parts."""

    def __init__(self, header, day_specs, footer):
        self.header = header
        self.days = [DayBreak(slot, routine) for slot, routine in day_specs]
        self.footer = footer

    def lines(self):
        return [self.header] + [day.render() for day in self.days] + [self.footer]

    def build(self):
        return "\n".join(self.lines())


class EntryWriter:
    """Validate the entry length and write it to ``entry.txt``."""

    MIN_LEN = 1
    MAX_LEN = 1000

    def __init__(self, out_dir=None):
        self.out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    def validate(self, text):
        if not self.MIN_LEN <= len(text) <= self.MAX_LEN:
            raise SystemExit("entry must be 1-1000 characters")
        return text

    def write(self, text):
        self.validate(text)
        os.makedirs(self.out_dir, exist_ok=True)
        path = os.path.join(self.out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(path, 0o644)
        return path


def build_entry():
    return PlanBuilder(HEADER, DAY_SPECS, FOOTER).build()


def plan_day_count():
    """Number of daily breaks in the plan (seven, one per day)."""
    return len(DAY_SPECS)


ENTRY = build_entry()


def main():
    EntryWriter().write(build_entry())


if __name__ == "__main__":
    main()
