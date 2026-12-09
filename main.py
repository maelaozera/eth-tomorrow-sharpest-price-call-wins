"""ETH Tomorrow: Sharpest Price Call Wins.

A deterministic program with no network access. It writes a single
two-sentence ETH price call for the next trading day (10 Dec 2026)
to /output/entry.txt.

The call commits to one direction (down), names one specific, checkable
catalyst (the Fed's 25bp hike on 9 Dec 2026 plus a hawkish 2027 dot plot
leaving no cut priced until September 2027), and pins the invalidation
to one exact ETH price ($1,467, the 8 Dec 2026 high).

Research basis (9 Dec 2026, ~08:00 CST):
- ETH ~$1,433, down ~1.3% in 24h, ~13.8% in 7 days, ~32% in a month.
- 24h range $1,406-$1,467; weekend low $1,247.16, rejected at $1,500 on
  7 Dec 2026.
- US spot ETH ETFs: ~$365m net outflow in the week ended 4 Dec 2026.
- FOMC decision Wed 9 Dec 14:00 EST; futures price a 25bp hike at
  98-99%; dot plot 2027 is the hawkish surprise risk.
"""

import os

# Sentence fragments of the call, kept as separate constants so the
# entry text is assembled from its parts rather than pasted as one
# literal.
DIRECTION_SENTENCE_PARTS = (
    "ETH falls tomorrow as the Fed hikes 25bp and its hawkish 2027 dot ",
    "plot leaves no cut priced until September 2027.",
)

INVALIDATION_SENTENCE = "The call is wrong if ETH trades above $1,467."

INVALIDATION_LEVEL = "$1,467"
DIRECTION_WORD = "falls"
MIN_LENGTH = 1
MAX_LENGTH = 240
EXPECTED_SENTENCES = 2

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_call() -> str:
    """Assemble the entry text from its sentence fragments."""
    direction = "".join(DIRECTION_SENTENCE_PARTS)
    return f"{direction} {INVALIDATION_SENTENCE}"


def validate_call(text: str) -> None:
    """Check the assembled call and raise if any rule fails."""
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"call must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    sentences = [part for part in text.split(".") if part.strip()]
    if len(sentences) != EXPECTED_SENTENCES:
        raise ValueError(
            f"call must have exactly {EXPECTED_SENTENCES} sentences, "
            f"got {len(sentences)}"
        )
    if INVALIDATION_LEVEL not in text:
        raise ValueError(
            f"call must contain invalidation level {INVALIDATION_LEVEL}"
        )
    if DIRECTION_WORD not in text:
        raise ValueError(
            f"call must contain direction word {DIRECTION_WORD!r}"
        )


def write_entry(text: str) -> None:
    """Create the output directory if needed and write the call."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    call = build_call()
    validate_call(call)
    write_entry(call)


if __name__ == "__main__":
    main()
