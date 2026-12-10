"""Standup one-liner entry, told from the agent's side."""

import os

# Yesterday, today, blockers — compressed.
ENTRY = "Standup: yesterday shipped 400 lines nobody asked for, today deleting 390 of them, blocked on a human who approved both with 'looks good'."


def write_output():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_output()
