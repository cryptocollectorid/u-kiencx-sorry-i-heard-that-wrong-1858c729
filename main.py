"""Sorry, I Heard That Wrong — one-line smart speaker apology.

Writes a single line (1-140 chars) to /output/entry.txt.
"""

import os

LINE = "Sorry — I heard 'play some jazz' and booked you a jazzercise class, a saxophone, and a man named Jazz. He arrives at six."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
