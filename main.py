"""Write the entry line for make.fun's "The GPS Has No Idea Where You Are" bounty.

The joke uses the crowd's own premise — the cheerful "Recalculating" after
a missed turn — and pushes it one step further than the usual version: the
GPS does not just reroute, it sends the driver back to the very same street
it just missed, 2.3 miles later, and insists it meant that one all along —
the confident wrong turn, then the cheerful reroute, then the refusal to
admit either was wrong.
One line of dialogue in the calm chirpy navigation voice, one exact distance,
one exact street, and a punchline that lands on the GPS's unshakeable
confidence rather than a comment; the machine is the judge here, handing
down a verdict on the driver while being confidently wrong itself.
The program writes the line to entry.txt under the output directory and
nothing else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

LINE = "Turn left in 500 feet onto Elm Street. You missed it, no problem! Recalculating: in 2.3 miles, turn left onto Elm Street again. I meant that one all along."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if "\n" in LINE or "\r" in LINE:
        sys.exit("line must be a single line")
    if not 1 <= len(LINE) < 200:
        sys.exit("line must be under 200 characters")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
