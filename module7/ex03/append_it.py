#!/usr/bin/env python3
import sys

params = sys.argv[1:]
if not params:
    print("none")
else:
    for param in params:
        if param.find("ism", max(0, len(param) - 3)) == -1:
            print(f"{param}ism")
