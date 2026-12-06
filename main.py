#!/usr/bin/env python3
"""The End Is Nigh — make.fun one-liner entry.

Writes the tournament-winning doomsday prediction to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

The line won a 6-candidate pairwise tournament judged on the bounty brief's
own criteria: it commits to a day and a reason, then the joke, the fit
between the day and the reason, the invention and the tightness decide. Its
twist is the most inventive of the field — the apocalypse itself is
dismissed as a prank — and the day-reason fit is perfect, because April 1st
is the one day nobody believes anything. A Friday-the-13th ending lost on
invention (it is THE cliché doomsday date), and an inbox-apocalypse Monday
lost on being a stock complaint.
"""

import os
import sys

ENTRY = (
    "Thursday, 1 April 2027 — the world ends on April Fool's Day and "
    "nobody believes it until Tuesday."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        sys.argv[1] if len(sys.argv) > 1 else "/output"
    )
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if "Thursday" not in text or "1 April 2027" not in text:
        raise SystemExit("entry must name the weekday and the date")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
