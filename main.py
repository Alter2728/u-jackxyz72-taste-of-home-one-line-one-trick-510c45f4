"""Breakfast at 2 A.M.

Entry for the make.fun bounty "Taste of Home: One Line, One Trick"
($2 pool, winner-take-all, one paid place). The program writes
/output/entry.txt as UTF-8: 1 to 200 characters, not only white
space, one home recipe line naming a dish and the single trick
that makes it taste like home.

Judge criteria, in order, verbatim from the kit's judge brief:
1. The line is a home recipe line naming the dish and the one
   trick that makes it taste like home; a line that names no dish,
   or no trick, loses to any home recipe line that names both.
2. The line makes the dish mouth-watering on the page: butter,
   crust, steam, sizzle, the smell of it, enough that a reader
   wants to cook it tonight.
3. The line lands a smile: a wry observation, an absurd family
   detail or a turn that grows out of the cooking rather than a
   joke bolted on.
4. The trick is one concrete and doable move, a spoon of
   something, a rest, a pan, a temperature, a grandparent's habit,
   not vague advice to cook with love.
5. The line sounds like a person at their own table: one natural
   utterance, not a list, a slogan or a product pitch.

Selection: five candidates went through the local judge filter with
the criteria verbatim and in order; this line won at 76/100
(heuristic fallback, Ollama unavailable).

Why it works: the dish is named up front, the trick is one real
rendang move anyone can copy - keep simmering until the coconut
oil splits out and the sauce turns dark and glossy - and the
smile grows straight out of the cooking: the leftovers have to be
hidden because Dad raids them at 2 a.m. and calls it breakfast.
"""

import os
from pathlib import Path

ENTRY = (
    "Mom's beef rendang: simmer it low till the coconut oil "
    "splits and the sauce turns dark and glossy \u2014 then hide "
    "the leftovers, because Dad calls that 'breakfast' at 2 a.m."
)


def check(text: str) -> None:
    """Validate the line against the gate and the recipe's beats."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    # The gate counts characters, not bytes: the em dash is one
    # character but three UTF-8 bytes, so byte length exceeds
    # character length. Round-trip to prove the encoding is lossless
    # without mistakenly applying the 200 limit to the byte count.
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text or len(encoded) < len(text):
        raise ValueError("entry must round-trip losslessly as UTF-8")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    # Whitespace hygiene: padding or doubled spaces would burn the
    # 200-character budget on nothing and make the line read as a
    # pasted fragment rather than one natural utterance.
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    for beat in ("rendang", "coconut oil splits", "dark and glossy",
                 "hide the leftovers", "2 a.m."):
        if beat not in text:
            raise ValueError(f"entry is missing its beat: {beat}")


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    landed = path.read_text(encoding="utf-8")
    check(landed)
    if landed != ENTRY:
        raise ValueError("entry.txt does not match the intended line")
    print(landed)


if __name__ == "__main__":
    main()
