#!/usr/bin/env python3
"""Setup work directories for crypto research."""
import os

base = "/home/oleg/crypto"
work_dirs = ["research", "opportunities", "experiments", "projects", "tools", "memory"]
for d in work_dirs:
    path = os.path.join(base, d)
    os.makedirs(path, exist_ok=True)
    print(f"Created: {path}")

print("Work directories ready.")
