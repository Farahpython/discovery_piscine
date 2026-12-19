#!/usr/bin/env python3
import sys

if len(sys.argv) < 2:
    print("none")

else:
    found = 0
    for s in sys.argv[1]:
        if s == "z":
            print("z", end="")
            found = 1
    print()
    if not found:
        print("none")
