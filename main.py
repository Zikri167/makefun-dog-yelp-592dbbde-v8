"""One-line Yelp review, filed by the dog who manages the night shift.

The review is assembled from the manager's own ledger: the star rating he
awards the household, the exact ritual he supervises, the floor-level
evidence his nose collected, the ruling he hands down, and his verdict.
Deterministic, offline, standard library only.
"""

import os
import stat

# The ledger, as kept from the rug.
RATING = "★★★★☆"
SHIFT = "I manage her 10:18 p.m. charger hunt"
EVIDENCE = ("cable behind the couch", "phone at 4%")
FINDING = "my nose finds the warm brick before her hands do"
RULING = "tribute accepted, corner released"
VERDICT = "Efficient den"


def compose_review() -> str:
    """Assemble the single review line from the night-shift ledger."""
    evidence = ", ".join(EVIDENCE)
    beats = [f"{RATING} {SHIFT}: {evidence}, {FINDING}; {RULING}.", f"{VERDICT}."]
    line = " ".join(beats)
    if not 1 <= len(line) <= 199:
        raise ValueError(f"review must be 1-199 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    return line


def main() -> None:
    line = compose_review()
    destination = os.environ.get("DOG_YELP_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
