"""Generate the 2 A.M. bank-account one-liner entry."""

import os
from pathlib import Path

LINE = (
    "2:14 AM Checking Alert: You just woke me up to pay $168.40 for a "
    "countertop nugget ice maker. Balance: $14.60. I'm reporting myself stolen."
)


def main() -> None:
    """Write the deterministic one-liner to entry.txt in the output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
