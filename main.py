"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one short pitch to entry.txt in the output directory.
Stdlib only, no network, deterministic.
"""

import os

TEXT = "Bake this 1 kg high-protein pizza tonight. Stir 300 g bread flour with 150 g Greek yogurt for a chewy, blistered crust; spread 70 g tomato sauce blended with 100 g cottage cheese, then cover with 200 g spiced chicken, 150 g mozzarella and 30 g parmesan. That kilo honestly lands near 160 g protein — about 20 g a slice — yet still eats like pizza: crisp edges, molten cheese, smoky chicken, tangy sauce. One bowl, one tray, your hottest home oven, 12 minutes. First try, no special kit, no compromise."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
    "/output" if os.path.isdir("/output") else "output"
)


def validate(text: str) -> None:
    """Raise ValueError unless text passes the 1-600 character gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > 600:
        raise ValueError("entry must be at most 600 characters")
    text.encode("utf-8")


def main() -> None:
    validate(TEXT)
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.replace(tmp, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise ValueError("entry.txt differs from TEXT after write")
    validate(written)


if __name__ == "__main__":
    main()
