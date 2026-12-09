"""The Funniest Thing Your Phone Would Say — make.fun entry.

Writes one line, the funniest thing the phone would say if it could talk,
in the phone's own voice, to /output/entry.txt. Standard library only.
"""

import os

LINE = "I watched him type 'I miss you' to his ex, delete it, then type it again. I kept the draft. He kept the denial."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
