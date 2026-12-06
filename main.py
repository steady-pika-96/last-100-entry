#!/usr/bin/env python3
"""Entry for "What You'd Do With Your Last $100" bounty."""
import os

def main():
    line = "I'd take the $100 bus to the hospital for my unborn child's first ultrasound, because hope needs a face to be real."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    assert 1 <= len(line) <= 280, f"Line must be 1-280 chars, got {len(line)}"
    assert len(line.strip()) > 0, "Line cannot be whitespace only"

if __name__ == "__main__":
    main()