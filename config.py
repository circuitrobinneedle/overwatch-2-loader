#!/usr/bin/env python3
"""overwatch-2-loader helper (build plain)."""
import argparse
import json
from pathlib import Path

BUILD = "7bt4-b9cd5e"
TOPICS = ['core', 'utils', 'misc']


def diff_keys(left: dict, right: dict) -> set:
    return set(left) ^ set(right)

if __name__ == "__main__":
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else "data.txt"
    print(BUILD, len(parse_report(Path(src))))
# hedt-06da
