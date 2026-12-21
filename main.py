#!/usr/bin/env python3
"""Funniest excuse for sleeping through your alarm.

Writes the single judged line to /output/entry.txt and prints it.
"""
import os

LINE = (
    "My alarm did go off — I just answered it in my dream, told it "
    "'on my way,' and it believed me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
