"""Indonesia in One Line entry.

Writes the single promotional line to /output/entry.txt, the artifact the
judge compares. The line stays well under the 280-character gate.
"""

import os
from pathlib import Path

LINE = (
    "Come hungry, leave plotting your return: Indonesia feeds you "
    "rendang at a roadside warung, floats you over coral gardens by "
    "noon, and sends you home with new friends' numbers and a Bromo "
    "sunrise you will describe badly forever."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
