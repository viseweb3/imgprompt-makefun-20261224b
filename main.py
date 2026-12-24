"""Write the entry text (137 of 140 characters allowed)."""

import os
from pathlib import Path

ENTRY = '{subject}, in its everyday place, side window light, shallow depth, a worn edge catching light, 35mm photo\na worn edge catching the light'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
