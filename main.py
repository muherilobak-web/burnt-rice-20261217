#!/usr/bin/env python3
"""Write the three-step burnt-rice rescue entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "1) Off heat; lift lid away so smoke escapes, no stirring. "
    "2) Gently spoon only top fluffy rice into a clean bowl, "
    "stopping well above burnt crust; never scrape in black flecks. "
    "3) Rest 5 minutes under dry clean towel, then fluff gently to "
    "separate grains and clear smoky smell."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
