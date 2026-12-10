#!/usr/bin/env python3
"""Beginner glazed donuts: validate the recipe entry and write entry.txt."""

import os
import sys
from pathlib import Path

ENTRY = """Beginner Glazed Donuts (makes 8)
Dough: 250g plain flour, 1 tsp instant yeast, 30g sugar, 1/2 tsp salt, 120ml warm milk, 1 egg, 30g melted butter.
Glaze: 100g icing sugar, 2 tbsp milk, 1/2 tsp vanilla.
1. Mix flour, yeast, sugar and salt. Add milk, egg and butter; stir to a shaggy dough, then knead 6-8 min until smooth and elastic.
2. Cover and rise in a warm spot 1 hour, until doubled.
3. Roll on a floured surface to 1.5cm thick. Cut 8cm rounds and 2.5cm holes; rest 20 min under a towel.
4. Heat 5cm neutral oil to 175C in a heavy pot. Fry 3 at a time, 60-75 sec per side, until deep golden. Drain on a rack.
5. Whisk glaze until pourable. Dip tops of warm donuts, let excess drip, set 10 min. Eat the same day.
Tips: milk at 38C (100F); hotter kills yeast. Keep oil near 175C (350F): cooler makes greasy donuts, hotter browns them before the centre cooks. Best fresh; leftovers keep 1 day airtight and revive 8 sec in a microwave."""

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    """Check the recipe against the 1-1000 character gate and brief."""
    if not text.strip():
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\r" in text:
        raise ValueError("entry must use plain LF line endings")
    total = len(text) + 1  # the trailing newline written to entry.txt
    if not MIN_CHARS <= total <= MAX_CHARS:
        raise ValueError(f"entry is {total} chars, outside the 1-1000 gate")
    for required in ("Donuts", "Dough:", "Glaze:", "Tips:"):
        if required not in text:
            raise ValueError(f"entry is missing required element: {required}")
    # A cookable recipe needs quantified ingredients, not just headings.
    for amount in ("250g", "120ml", "100g", "1 tsp", "2 tbsp"):
        if amount not in text:
            raise ValueError(f"entry is missing ingredient amount: {amount}")
    # All five numbered steps must be present, in order, at line starts.
    lines = text.split("\n")
    step_lines = [line for line in lines if line[:2] in
                  ("1.", "2.", "3.", "4.", "5.")]
    if [line[0] for line in step_lines] != ["1", "2", "3", "4", "5"]:
        raise ValueError("entry must contain steps 1-5 in order")
    # Beginner-followable means explicit times and temperatures.
    for marker in ("6-8 min", "1 hour", "20 min", "60-75 sec",
                   "175C", "38C", "350F"):
        if marker not in text:
            raise ValueError(f"entry is missing time/temperature: {marker}")
    # Clean plain text: ASCII only (chars == bytes), no blank or
    # space-padded lines, no tabs or double spaces.
    if not text.isascii():
        raise ValueError("entry must be plain ASCII")
    if "\t" in text or "  " in text:
        raise ValueError("entry must not contain tabs or double spaces")
    if any(not line or line != line.strip() for line in lines):
        raise ValueError("entry has a blank or space-padded line")
    return text + "\n"


def output_path():
    """Return where entry.txt goes, honouring MAKEFUN_OUTPUT_DIR."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return Path(directory) / "entry.txt"
    return Path.cwd() / "entry.txt"


def write_entry(data):
    """Write entry.txt with read-back verification and a cwd fallback."""
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    except OSError:
        path = Path.cwd() / "entry.txt"
        path.write_bytes(data)
    if path.read_bytes() != data:
        raise RuntimeError("read-back verification failed for entry.txt")
    return path


def main():
    payload = validate(ENTRY)
    write_entry(payload.encode("utf-8"))
    sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
