"""Write one short vanilla-coffee room scent recipe for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = (
    "200 ml water, 1 tbsp coffee, 1 tsp vanilla. "
    "Simmer five minutes. Coffee softening into vanilla, nothing sharp."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    folder = Path(out_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
