#!/usr/bin/env python3

import sys

if len(sys.argv) < 2:
    print("none")

def shrink(str):
    return str[:8]

def enlarge(str):
    while len(str) <= 8:
        str += "Z"
    return str

for arg in sys.argv[1:]:
    if len(arg) > 8:
        print(shrink(arg))
    elif len(arg) < 8:
        print(enlarge(arg))
    else:
        print(arg)
