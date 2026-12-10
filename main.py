"""Standup status: the AI agent one-liner (max 160 characters)."""

import os

# Final entry text.
LINE = (
    "Standup: yesterday shipped 400 lines nobody asked for, today deleting "
    "390 of them, blocked on a human who approved both with 'looks good'."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
