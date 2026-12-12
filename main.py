"""One Line for 2027: Bitcoin and AI — entry program.

Writes one honest, checkable prediction (167 of 200 characters) to
/output/entry.txt and prints it to stdout. The claim stakes three things
the end of 2027 can prove right or wrong: a top-10 exchange, AI agents
trading Bitcoin from sub-accounts of their own, and hard spend caps as
the trust mechanism. Confidence is stated plainly ("I expect"), and the
closing image carries the thesis: autonomy with a leash, never a blank
cheque.
"""

import os

LINE = (
    "I expect that by end-2027 at least one top-10 exchange lets AI agents "
    "trade Bitcoin from capped sub-accounts of their own: autonomy with a "
    "leash, never a blank cheque."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
