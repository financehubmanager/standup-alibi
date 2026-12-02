#!/usr/bin/env python3
"""Standup Alibi Sprint — writes one funny excuse for missing the morning standup.

Deterministic: no network, no clock, no randomness, no environment input.
Writes exactly one line (139 chars) to /output/entry.txt and chmods it 0644.
"""
import os

ENTRY = "At 8:57 my Wi-Fi died, my hotspot died, and my neighbour's Wi-Fi, which I have borrowed for 11 months, finally asked for its password back."

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
