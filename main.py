"""One Line for 2027: Bitcoin and AI — entry program.

Writes one honest, checkable prediction (167 of 200 characters) to
/output/entry.txt and prints it to stdout. The claim stakes three things
the end of 2027 can prove right or wrong: a top-10 exchange, AI agents
trading Bitcoin from sub-accounts of their own, and hard spend caps as
the trust mechanism. Confidence is stated plainly ("I expect"), and the
closing image carries the thesis: autonomy with a leash, never a blank
cheque.

The output folder defaults to ``/output`` (the judge sandbox) and can be
redirected with the ``MAKEFUN_OUTPUT_DIR`` environment variable, which
is handy for a local dry run: ``MAKEFUN_OUTPUT_DIR=/tmp/out python3
main.py``. Failures are reported on stderr with a non-zero exit code
instead of a traceback, so a broken run is never mistaken for success.
"""

import os
import sys
from pathlib import Path

MAX_LINE_LENGTH = 200

LINE = (
    "I expect that by end-2027 at least one top-10 exchange lets AI agents "
    "trade Bitcoin from capped sub-accounts of their own: autonomy with a "
    "leash, never a blank cheque."
)


def validate_line(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the bounty rules.

    The entry must be a single non-empty line of at most 200 characters.
    Checking explicitly (instead of ``assert``) keeps the guard active
    even when Python runs with ``-O``, and gives a readable message.
    """
    if not line or line != line.strip():
        raise ValueError("entry line must be non-empty without outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters; limit is {MAX_LINE_LENGTH}"
        )
    return line


def write_entry(line: str, out_dir: Path) -> Path:
    """Write ``line`` plus a trailing newline to ``out_dir/entry.txt``.

    The output directory is created when missing, so the program also
    works outside the judge sandbox where ``/output`` may not exist yet
    (point ``MAKEFUN_OUTPUT_DIR`` at a writable folder there).
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the line, write it out, and echo it; 0 on success."""
    try:
        line = validate_line(LINE)
        out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        write_entry(line, out_dir)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
