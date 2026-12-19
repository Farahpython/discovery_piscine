#!/usr/bin/env python3

import re
import sys

if len(sys.argv) != 3:
    print("none")
else:
    result = re.findall(sys.argv[1], sys.argv[2], re.IGNORECASE)
    print(len(result) if result else "none")
