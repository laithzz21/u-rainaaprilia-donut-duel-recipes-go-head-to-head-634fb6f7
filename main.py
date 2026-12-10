#!/usr/bin/env python3
"""Donut Duel: validate and write a beginner glazed donut recipe."""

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
AIM_MIN = 850
AIM_MAX = 980


def validate(text):
    """Check the recipe against the gate and brief requirements."""
    if not text or text != text.strip():
        raise ValueError("entry is empty or has outer whitespace")
    total = len(text) + 1  # include trailing newline
    if not MIN_CHARS <= total <= MAX_CHARS:
        raise ValueError(f"entry is {total} chars, outside 1-1000 gate")
    if not AIM_MIN <= total <= AIM_MAX:
        raise ValueError(f"entry is {total} chars, outside 850-980 aim")
    for required in ("250g", "yeast", "Glaze:", "175C", "knead", "rise", "Fry"):
        if required not in text:
            raise ValueError(f"entry is missing required element: {required}")
    # A cookable recipe needs every numbered step and clean lines.
    for step in ("1.", "2.", "3.", "4.", "5."):
        if f"\n{step} " not in text:
            raise ValueError(f"entry is missing step {step}")
    if any(line != line.rstrip() or not line for line in text.split("\n")):
        raise ValueError("entry has a blank line or trailing whitespace")
    if "\r" in text or "\t" in text:
        raise ValueError("entry must use plain newlines and spaces")
    # Times and temperatures are what make this followable for a beginner.
    for marker in ("6-8 min", "1 hour", "20 min", "60-75 sec", "38C", "350F"):
        if marker not in text:
            raise ValueError(f"entry is missing time/temperature: {marker}")
    return text + "\n"


def output_path():
    """Return entry.txt path, honouring MAKEFUN_OUTPUT_DIR."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return Path(directory) / "entry.txt"
    return Path.cwd() / "entry.txt"


def write_entry(data):
    """Write entry.txt, falling back to cwd on OSError, then verify."""
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    except OSError:
        path = Path.cwd() / "entry.txt"
        path.write_bytes(data)
    if path.read_bytes() != data:
        raise RuntimeError("read-back verification failed")
    return path


def main():
    payload = validate(ENTRY)
    write_entry(payload.encode("utf-8"))
    sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
