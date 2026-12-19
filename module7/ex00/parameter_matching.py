#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("none")
    
else:
    parameter = input("What was the parameter? ")
    if parameter != sys.argv[1]:
        print("Nope, sorry...")
    else:
        print("Good job!")
