"""Write one funny excuse for being late to work to entry.txt.

The gate wants UTF-8 text of 1 to 140 characters. The line is spoken
to a manager, so it needs a clear setup and a punchline that lands
out loud. Draft two swaps the slow-elevator excuse for a tighter one:
a wrong GPS route through a rich neighborhood, ending on a salary
jab the manager is the perfect audience for.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my GPS took me through a neighborhood so nice "
    "I had to slow down and reconsider my salary."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
