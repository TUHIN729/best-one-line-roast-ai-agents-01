#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes one single-sentence roast of overhyped AI agents to
/output/entry.txt. Gate: UTF-8, 1-160 characters, not only whitespace.
"""

import os

ENTRY = (
    "We replaced one intern with 47 agents, and now the agents hold "
    "a standup to discuss why nothing ships."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate is 1-160"
    assert text.count("\n") == 0, "entry must be a single line"
    assert text.endswith(".") and text.count(".") == 1, (
        "entry must be exactly one sentence"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
