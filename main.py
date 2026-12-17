# SPDX-License-Identifier: MIT
# Revision: amounts re-checked — 184g wax + 16g fragrance = 200g, 8% load.
"""Write a DIY scented-candle recipe entry to entry.txt."""

import os
from pathlib import Path

ENTRY_NAME = "Mahogany Teakwood-Inspired Kitchen Candle"

ENTRY = """Mahogany Teakwood-Inspired Kitchen Candle (original DIY, not a proprietary formula)
Makes one 200g candle in a 70mm jar.
You need: 184g soy-coconut wax + 16g fragrance blend (8% load) = 200g total.
Fragrance: 6g rich mahogany + 4g black teakwood + 4g dark oak + 2g frosted lavender = 16g.
Wick: CD-12 cotton wick (for a 70mm jar), centered and held taut.
1. Melt wax in a double boiler to 75C; never heat it directly.
2. Off the heat, cool to 65C, add fragrance, and stir gently for 2 minutes.
3. Cool to 57C, then pour slowly into a warmed jar, avoiding bubbles.
4. Cool undisturbed 24 hours at room temperature, trim wick to 6mm, and cure 7-14 days before first burn.
Safety: burn on a heatproof surface for at most 4 hours, never leave unattended, and keep away from children, pets, drafts, and flammables. Stop when 10mm of wax remains.
"""


def main() -> None:
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
