#!/usr/bin/env python3
"""Rendang Daging Sapi — one perfect Indonesian dish.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the
same bytes on every run. The gate the sealed scorer enforces: UTF-8 text
of 1 to 1000 characters, not only white space.
"""
import os
import sys

RECIPE = (
    "Rendang Daging Sapi (West Sumatra, serves 4)\n"
    "\n"
    "Lemongrass and coconut milk reduce to a dark, oily gloss: beef so "
    "tender it yields to a spoon, coated in spice, not swimming in sauce.\n"
    "\n"
    "Ingredients: 500 g beef chuck, cubed; 400 ml coconut milk; 2 stalks "
    "lemongrass, bruised; 3 kaffir lime leaves; 2 bay leaves; 1 cinnamon "
    "stick; 1 tsp tamarind paste; 1 tbsp palm sugar; salt to taste. "
    "Spice paste: 8 shallots, 4 garlic cloves, 3 red chillies, 2 cm each "
    "galangal, ginger, turmeric, 1 tsp coriander, 1/2 tsp cumin.\n"
    "\n"
    "Steps: 1. Blend the paste until smooth. 2. Simmer paste, lemongrass, "
    "lime leaves, bay and cinnamon in the coconut milk over medium heat "
    "until fragrant and the oil separates, about 10 minutes. "
    "3. Add beef, tamarind and palm sugar; bring to a boil, then lower "
    "to the lowest heat. 4. Cook uncovered 2.5 to 3 hours, stirring "
    "every 15 minutes, until the milk reduces to a dark, thick coating "
    "and the meat is fork-tender. 5. Season with salt, rest 10 minutes, "
    "serve with steamed rice."
)

# The gate the sealed scorer enforces: 1 to 1000 characters.
MAX_CHARS = 1000


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    data = RECIPE.encode("utf-8")
    if not 1 <= len(RECIPE) <= MAX_CHARS:
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(RECIPE)}",
              file=sys.stderr)
        return 1
    if not RECIPE.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != RECIPE:
        print("verification failed: text mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(data)} bytes, {len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
