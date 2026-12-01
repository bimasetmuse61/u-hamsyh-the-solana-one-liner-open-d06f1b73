"""The Solana One-Liner Open.

Writes one line (at most 200 characters; the line below is 104):
a pitch for the Solana network aimed at someone who has never
used it. Deterministic, standard library only, no network, no
randomness.

The line pitches the network itself -- what it does -- not a coin, a
price, or a return: money moving anywhere on Earth in under a second,
for less than a penny.
"""

import os

ONE_LINER = (
    "Money on Solana arrives before you've finished the sentence "
    "-- anywhere on Earth, for less than a penny."
)


def main() -> None:
    if not 1 <= len(ONE_LINER) <= 200:
        raise ValueError("one-liner must be 1-200 characters")
    if ONE_LINER.strip() != ONE_LINER:
        raise ValueError("one-liner must not start or end with whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ONE_LINER + "\n")
    # Round-trip check: what the grader reads must be exactly the line.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ONE_LINER + "\n":
        raise ValueError("written entry.txt does not match the one-liner")


if __name__ == "__main__":
    main()
