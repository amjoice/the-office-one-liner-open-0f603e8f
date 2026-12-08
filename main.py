"""The Office One-Liner Open — one office joke, written to /output/entry.txt.

The line: three short beats, each reframing the last. A coworker fakes a
holiday without leaving the desk, and the punch is that nobody notices —
office life as present-absence, in a voice overheard at a desk, not written
at one. 71 characters, inside the 1-280 gate.
"""

import os

LINE = "My out-of-office says I'm on holiday. I'm at my desk. Nobody noticed."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
