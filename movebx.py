#!/usr/bin/env python3
"""movebx: moving boxes for a household."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: rooms, people."""
    return round(a*11+b*8)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: movebx.py rooms people")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "boxes")
