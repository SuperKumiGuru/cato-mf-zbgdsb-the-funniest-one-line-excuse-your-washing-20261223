#!/usr/bin/env python3
# Washing machine's excuse: heavy denim overloading delicates drum, jamming agitator.
"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock."""

import os
import sys

ENTRY = "You crammed heavy denim into my delicates drum, jamming the agitator — I ate one sock as a mechanic's lien."

def main() -> int:
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
