#!/usr/bin/env python3

farah_list = [2, 8, 9, 48, 8, 22, -12, 2]
new_list = []

for f in farah_list:
    if f > 5:
        new_list.append(f + 2)
    else:
        continue
print(f"Original list: {farah_list}")
print(f"New list: {sorted(set((new_list)))}")
