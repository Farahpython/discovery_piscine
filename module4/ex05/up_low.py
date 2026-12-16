#!/usr/bin/env python3 

sentence = input()
for s in sentence:
    if s.isupper():
        print(s.lower(), end="")
    else:
        print(s.upper(), end="")
print()
