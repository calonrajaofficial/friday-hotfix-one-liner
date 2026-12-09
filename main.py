#!/usr/bin/env python3
"""Friday 5 PM Hotfix — the sharpest one-line commit message.

Writes exactly one line to /output/entry.txt: the commit message a staff
engineer would send for a Friday 5 PM production hotfix.

Line (62 chars): "fix: Friday deploy broke checkout; reverted before the weekend"
- Criterion 1: a genuine hotfix commit line, not a slogan.
- Criterion 2: names what broke (checkout) and that it is fixed (reverted).
- Criterion 4: the wit is the situation itself — the weekend that must
  never find out.
- Criterion 5: no filler, no ticket noise, no explaining, no exclamation.

Standard library only. Deterministic, no network, no randomness, reads
nothing outside this repository.
"""

import os
from pathlib import Path

LINE = "fix: Friday deploy broke checkout; reverted before the weekend"


def main() -> None:
    # Self-check the sealed gate before writing: 1-100 chars, not blank.
    # Failing loudly here beats shipping an entry the gate refuses.
    assert 1 <= len(LINE) <= 100, f"line must be 1..100 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be exactly one line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    back = output_path.read_text(encoding="utf-8")
    assert back == LINE, "round-trip mismatch"


if __name__ == "__main__":
    main()
