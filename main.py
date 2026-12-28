#!/usr/bin/env python3
"""Write the one-sentence umbrella excuse entry."""
import os
import stat
from pathlib import Path

ENTRY = (
    "I did not break, I resigned: after two hundred polite drizzles, "
    "you asked me to fight a sideways waterfall with three ribs and a dream."
)
LIMIT = 200


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)

    # Read-back verification: exact content, one line, within the limit.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY + "\n", "entry.txt content mismatch"
    assert "\n" not in written.strip(), "entry must be one line"
    assert 1 <= len(ENTRY) <= LIMIT, f"entry length {len(ENTRY)} exceeds {LIMIT}"
    assert stat.S_IMODE(target.stat().st_mode) == 0o644, "entry.txt must be 644"
    assert written.strip() == ENTRY and written.endswith("\n")
    # One sentence: a single terminal period.
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    print(f"verified {target} ({len(ENTRY)}/{LIMIT} chars): {ENTRY}")


if __name__ == "__main__":
    main()
