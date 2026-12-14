"""Entry for "The Funniest One-Line Late Excuse".

The excuse blames the GPS, but the turn is kindness: after enough
"recalculating", the driver decides they are both lost and stops
to comfort the navigator instead of following it. The line is
assembled from those named parts and written to
/output/entry.txt; the gate accepts 1 to 160 characters.
"""

import os

CHAR_LIMIT = 160
APOLOGY = "Sorry I'm late"
CULPRIT = "my GPS"
REFRAIN = "recalculating"
ASSUMPTION = "we were both lost"
KINDNESS = "stopped to comfort it"

LINE = (
    f"{APOLOGY}: {CULPRIT} said '{REFRAIN}' so many times "
    f"I assumed {ASSUMPTION} and {KINDNESS}."
)


def main() -> None:
    assert 1 <= len(LINE) <= CHAR_LIMIT, f"entry must be 1-{CHAR_LIMIT} chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
