"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl. Stdlib only, no network, deterministic.
"""

import os

LINE = "Drizzle smoky black-garlic oil over the steaming noodles and watch it bloom into inky ribbons that turn the broth dark, nutty and unmistakably ramen-shop."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, path)
    # Self-check: the file must be exactly the line and pass the gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt differs from LINE"
    assert 1 <= len(written) <= 180 and written.strip(), "gate failed"


if __name__ == "__main__":
    main()
