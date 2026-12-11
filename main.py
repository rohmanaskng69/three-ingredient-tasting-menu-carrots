#!/usr/bin/env python3
"""Three-ingredient home recipe entry: tasting-menu carrots.

Writes the one-line recipe (carrots, miso, butter — dry-blistered, then
basted in foaming miso butter) to entry.txt in the output directory.
Deterministic, no network, no secrets.
"""

import os

LINE = (
    "Blister whole carrots dry 10 minutes, baste in foaming miso butter: "
    "hazelnut aroma, jammy centres, charred caramel edges — tasting-menu carrots."
)


def check_gate(line: str) -> None:
    """Gate: one line, 1-160 UTF-8 characters, three named ingredients."""
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, gate is 1-160"
    assert "\n" not in line, "entry must be a single line"
    for ingredient in ("carrots", "miso", "butter"):
        assert ingredient in line, f"missing named ingredient: {ingredient}"


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)
    # Read back so a truncated or re-encoded write fails here, not at grading.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == LINE, "entry.txt is not byte-identical to LINE"


if __name__ == "__main__":
    main()
