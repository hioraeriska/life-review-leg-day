"""Entrypoint: write the one-line life-review entry to entry.txt.

The output directory comes from MAKEFUN_OUTPUT_DIR and defaults to
/output. The file contains exactly the entry text, with no trailing
newline, so repeated runs are byte-for-byte deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "One star for January me, who paid $612 for a gym; "
    "five for December me, who paid $40 to leave and calls it leg day."
)


def write_entry(output_dir: Path) -> Path:
    """Write ENTRY into output_dir/entry.txt and return that path."""
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry(Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
