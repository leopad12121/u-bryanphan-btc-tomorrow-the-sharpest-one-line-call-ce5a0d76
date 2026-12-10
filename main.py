"""Write one exact BTC/USD close call for tomorrow (Dec 11, 2026) with
its single catalyst, in one sentence, to /output/entry.txt.

The call: Bitcoin closes tomorrow at $51,400 as November CPI prints
3.7% and shorts cover above the $51,100 high. BTC traded ~$50,000-
$51,000 on Dec 10 after the Fed hiked 25bp on Dec 9 and signalled two
more hikes in 2027; November CPI prints Dec 10 at 8:30am ET, expected
-0.1% MoM / 3.7% YoY. A print at 3.7% takes the hawkish edge off the
hike and forces shorts to cover above BTC's $51,100 24-hour high.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

CALL = "Bitcoin closes tomorrow at $51,400 as November CPI prints 3.7% and shorts cover above the $51,100 high."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
