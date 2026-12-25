"""Reusable image-prompt entry, exactly two lines.

Line one is the template that works for any subject; line two
forces the worn edge, the detail that makes the photo feel lived-in
instead of generated.
"""

import os
from pathlib import Path

PROMPT_LINE = (
    "{subject}, in its everyday place, side window light, shallow "
    "depth, a worn edge catching light, 35mm photo"
)
FORCED_DETAIL = "a worn edge catching the light"
LIMIT = 140


def render() -> str:
    text = PROMPT_LINE + "\n" + FORCED_DETAIL
    assert len(text) <= LIMIT, len(text)
    assert text.count("\n") == 1
    assert text == text.strip()
    return text


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
