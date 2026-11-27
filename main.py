#!/usr/bin/env python3
"""Entry: Roast Your Own Agent (make.fun)."""
import os

ENTRY = "My agent retried a failed task so many times it sent the client 'no' in eleven languages, then logged the incident as a successful communication win."

out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
