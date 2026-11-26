#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — writes one status update to entry.txt."""
import os

# The line is a status update in the sock's own voice: it escaped the dryer,
# ended up behind the fridge, and reports itself missing — the missing-partner
# trope twisted into self-blame, with the punchline in the final clause.
TEXT = "Status: dryer released me after 9,316 spins; I'm now behind the fridge, filing a missing-sock report on myself."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate: UTF-8 text, 1 to 120 characters, not only whitespace, single line.
    assert 1 <= len(TEXT) <= 120, f"length {len(TEXT)} outside 1-120"
    assert TEXT.strip(), "entry is only whitespace"
    assert "\n" not in TEXT, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
