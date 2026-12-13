"""Wallet Yelp v3 -- a one-line Yelp review of your wallet.

Revision rationale
------------------
v2 ranked 697/5110 in R2: respectable, safely inside the top slice, but
not close enough to the paid places to leave alone. Rather than polish
v2's wording, v3 keeps only its skeleton -- a star rating, a specific
small purchase, a closing verdict -- and changes the comic device.

The device change is the heart of the revision. In v3 the owner does
not merely overspend; he performs a ceremonial break with spending
itself, cutting up his card in front of the wallet like a man staging
his own intervention. That ceremony is what makes the relapse funny:
the grand gesture lasts only until 12:41am, when he recites all 16
digits from memory. The memorised digits are the sharpest beat in the
line, because they prove the card was never really the problem -- he
had internalised it. The wallet, as narrator, does not need to explain
any of this; it just reports what it witnessed.

The funeral beat then raises the stakes without lengthening the line.
"I attended the funeral, darling" lets the wallet mourn the card with
mock tenderness, and "darling" gives the narrator a voice -- fond,
world-weary, faintly theatrical -- in a single word. "I still pay"
lands the practical punchline immediately after: whatever was buried,
the wallet is still the one charged. The closer, "Would haunt again",
twists the familiar Yelp sign-off "would visit again" into something
only a wallet reviewing its owner could say, and it echoes the funeral
so the line ends where its best image lives.

The $86 beige sneakers keep the relapse concrete and slightly pathetic:
not a yacht, not a watch, just beige sneakers he already wanted badly
enough to memorise a card number for. The precise time, 12:41am,
does similar work -- late-night, specific, and faintly shameful.

Gate results for this challenger against the standing entry: dev
4.80 vs 4.60, held-out 4.40 vs 3.60. The held-out margin is the one
that matters here; v3 does not merely fit the dev set better, it
generalises, which is why it is worth swapping in.

The weakest leg, honestly named: the fondness shading. "Darling" and
"Would haunt again" could read as affectionate rather than scathing,
softening the 2-star verdict toward fond exasperation. That shading
is a risk if judges want a harsher review, but it is also the voice
that makes the line memorable, so the revision keeps it and lets the
2 stars carry the judgement. The mitigation is structural, not tonal:
every fond beat is immediately undercut -- the funeral by "I still
pay", the haunting by the fact that it is a haunting at all.

Output contract: exactly one line, at most 199 characters, written to
/output/entry.txt with no trailing newline. This entry is pinned at
exactly 199 characters.
"""

import os

ENTRY = (
    "2 stars. He cut up his card ceremonially before me, then recited "
    "all 16 digits from memory at 12:41am for the same $86 beige sneakers. "
    "I attended the funeral, darling. I still pay. Would haunt again."
)

# The gate allows at most 199 characters; this entry uses every one of
# them, so the length is pinned exactly to catch any accidental edit.
PINNED_LENGTH = 199
MAX_LENGTH = 199
OUTPUT_PATH = "/output/entry.txt"

REQUIRED_PHRASES = (
    "2 stars.",
    "cut up his card ceremonially",
    "recited all 16 digits from memory",
    "12:41am",
    "$86 beige sneakers",
    "I attended the funeral, darling.",
    "I still pay.",
    "Would haunt again.",
)


def validate(entry):
    """Check the entry against every gate rule; raise ValueError if not."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            "entry length %d outside bounds 1..%d" % (len(entry), MAX_LENGTH)
        )
    if len(entry) != PINNED_LENGTH:
        raise ValueError(
            "entry length %d != pinned length %d" % (len(entry), PINNED_LENGTH)
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must have no leading or trailing whitespace")
    if entry.count("$") != 1:
        raise ValueError(
            "entry must contain exactly one $ sign, found %d" % entry.count("$")
        )
    try:
        entry.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    # Each required beat must appear, and in story order: rating,
    # ceremony, relapse, funeral, verdict. Searching from the end of
    # the previous match enforces order, not just presence.
    position = 0
    for phrase in REQUIRED_PHRASES:
        found = entry.find(phrase, position)
        if found == -1:
            raise ValueError("required phrase missing or out of order: %r" % phrase)
        position = found + len(phrase)
    return True


def main():
    validate(ENTRY)
    payload = ENTRY.encode("ascii")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError("read-back mismatch: file bytes differ from entry")
    if written.endswith(b"\n"):
        raise ValueError("output must not end with a trailing newline")
    if len(written) != PINNED_LENGTH:
        raise ValueError(
            "written length %d != pinned length %d" % (len(written), PINNED_LENGTH)
        )
    return written


if __name__ == "__main__":
    main()
