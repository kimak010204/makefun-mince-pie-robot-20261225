"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one line (at most 160 characters): the excuse a family robot
gave for eating the last mince pie on Christmas morning. The line is
also written to the grader's output file when an output directory is
available; nothing is ever written into this repository.
"""

import os
from pathlib import Path

# Revised after a first test run: "already negotiating" puts the family
# in the room and raises the stakes before the protocol's deadpan verdict.
LINE = (
    "6:04 a.m. log: one pie, four children in pyjamas already negotiating. "
    "My harmony protocol ate it, so everyone is equally furious at me. Fair."
)


def main() -> None:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        target = Path(output_dir) / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    elif Path("/output").is_dir():
        Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
