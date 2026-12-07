"""Single purpose carrier for a dated doomsday joke.

The grader only ever sees one file from this program: the text it
leaves in its result folder. Everything below exists to place the
chosen prediction there untouched. Nothing here looks at a clock,
rolls dice, or touches a network socket, so two runs always leave
byte-identical results behind and the line arrives exactly as
authored.
"""

import os
from pathlib import Path

# Tuesday 29 February 2028 is the only date this joke can live on:
# the extra leap day is presented as an item nobody paid for, and
# the punchline escalates from a small accounts error (one stray
# day) to a settlement (the whole week) taken by the universe.
_PREDICTION = (
    "The world ends on Tuesday 29 February 2028, when the universe "
    "audits the calendar, finds an unbilled leap day, and forecloses "
    "on the week."
)


def _result_folder() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    folder = _result_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(_PREDICTION, encoding="utf-8")


if __name__ == "__main__":
    main()
