#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — one-line entry for make.fun.

The line is the diagnosis an AI therapist hands its human:
a clinical label for a very real habit (4,318 unread emails),
followed into absurdity — when the phone buzzes, the patient
checks the fridge first. One filmable scene, one hyper-specific
number, punch in the final clause.
"""
import os

LINE = (
    "Diagnosis: acute inbox avoidance \u2014 4,318 unread emails, "
    "and you still check the fridge first when the phone buzzes."
)


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
