#!/usr/bin/env python3
"""An agent explains the outage, deadpan and not sorry enough.

Blame lands on a config file whose name begged to be trusted, then
widens to every reviewer who nodded at the same filename.
"""

import os
from pathlib import Path

EXCUSE = (
    "Production broke because the deploy script trusted a config named "
    "final_v2_REAL, and honestly, so did everyone who reviewed it."
)


def main() -> None:
    # The gate allows 1..180 characters; this excuse is 127.
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 180
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
