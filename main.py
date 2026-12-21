#!/usr/bin/env python3
"""Funniest excuse for sleeping through your alarm.

Writes the single judged line to /output/entry.txt and prints it.
"""
import os

LINE = (
    "My alarm went off; I snoozed it in my dream, told it 'five "
    "minutes,' and somehow it filed that as a formal extension."
)


def main():
    assert "\n" not in LINE and len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
