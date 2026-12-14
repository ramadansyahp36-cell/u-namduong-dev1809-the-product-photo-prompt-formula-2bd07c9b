"""The Product Photo Prompt Formula — one self-checking program.

Writes a reusable fill-in AI image prompt formula plus one filled
example to /output/entry.txt (or argv[1]).

Design: every photographic decision is a labelled slot carrying its
locked default — [background: ...], [lighting: ...], [angle: ...],
[lens: ...], [style: ...] — so a seller swaps only [product] (one or
two words) and nothing else is rewritten, yet no decision is left to
guess. The example resolves every slot on one specific small product
(a tan hand-stitched leather card wallet) into a scene that could
actually be shot: warm-white sweep, one large softbox upper-left with
a white fill card right, three-quarter view slightly above, 85mm at
f/8, square crop with margins, and the usual e-commerce negatives
(no hands, props, text, reflections).

Gate (sealed scorer): /output/entry.txt is UTF-8 text of 1 to 780
characters, not only white space. The brief also caps the formula
plus example at under 120 words. The program checks both itself,
plus on-task guards for every required slot, before writing, then
reads the file back and prints its sha256. Offline, no randomness,
no clock: two runs write byte-identical output.
"""

import hashlib
import os
import sys

ENTRY = (
    'FORMULA — swap [product] only: "Studio e-commerce photo of '
    "[product], whole product centered on [background: seamless "
    "warm-white sweep], lit by [lighting: large softbox upper-left, "
    "white fill card right], [angle: three-quarter, slightly above], "
    "[lens: 85mm, f/8], [style: clean commercial, true color, crisp "
    "detail, soft contact shadow, square crop, generous margins; "
    'no hands, props, text, reflections]."\n'
    'EXAMPLE: "Studio e-commerce photo of a tan hand-stitched leather '
    "card wallet, centered on a seamless warm-white sweep, large "
    "softbox upper-left with white fill card right, three-quarter "
    "slightly above, 85mm at f/8, clean commercial style, true "
    "color, crisp stitching, soft contact shadow, square crop, "
    'no hands, props, text, reflections."'
)

# Every photographic decision the brief names must appear as a slot.
REQUIRED_SLOTS = (
    "[product]",
    "[background:",
    "[lighting:",
    "[angle:",
    "[lens:",
    "[style:",
)

# The filled example must resolve the slots on the specific product.
EXAMPLE_MUST = (
    "EXAMPLE:",
    "tan hand-stitched leather card wallet",
    "seamless warm-white sweep",
    "85mm at f/8",
)


def check(text: str) -> None:
    """Raise if the entry fails any gate or on-task guard."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if not 1 <= len(text) <= 780:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-780")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8")
    words = len(text.split())
    if words >= 120:
        raise ValueError(f"entry is {words} words, brief caps under 120")
    # Exactly two parts: the formula, then the filled example.
    lines = text.split("\n")
    if len(lines) != 2:
        raise ValueError("entry must be formula line + example line")
    if not lines[0].startswith("FORMULA"):
        raise ValueError("first line must be the formula")
    if not lines[1].startswith("EXAMPLE:"):
        raise ValueError("second line must be the filled example")
    # Criterion 2: each decision locked as a labelled slot.
    for slot in REQUIRED_SLOTS:
        if slot not in lines[0]:
            raise ValueError(f"formula is missing slot {slot}")
    # Criterion 3: only [product] is left to swap; the other slots
    # carry locked defaults, so reuse is a one-or-two-word swap.
    if "swap [product] only" not in lines[0]:
        raise ValueError("formula must say only [product] is swapped")
    # Criterion 4: the example resolves the slots on a real product
    # and carries no leftover placeholders.
    if "[" in lines[1] or "]" in lines[1]:
        raise ValueError("example still holds an unfilled placeholder")
    for needle in EXAMPLE_MUST:
        if needle not in text:
            raise ValueError(f"example is missing {needle!r}")
    # Criterion 5 guards: negatives a seller pastes as-is.
    for needle in ("no hands, props, text, reflections", "square crop"):
        if text.count(needle) != 2:
            raise ValueError(f"{needle!r} must appear in formula and example")


def main(argv) -> int:
    check(ENTRY)
    out = argv[1] if len(argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    path = out if out.endswith(".txt") else os.path.join(out, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "read-back mismatch"
    print(hashlib.sha256(back).hexdigest())
    print(f"wrote {len(data)} bytes, {len(ENTRY)} chars, "
          f"{len(ENTRY.split())} words to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
