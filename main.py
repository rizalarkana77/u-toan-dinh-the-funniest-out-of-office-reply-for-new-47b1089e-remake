# SPDX-License-Identifier: MIT
"""Write one out-of-office reply for New Year's Day to entry.txt."""

import os

# The joke in beats: a genuine holiday auto-reply first, then the
# inbox offers the sender an alibi by re-dating their email, and the
# punchline is the pact of silence about both of them being here.
OPENING = "I'm out for New Year's Day"
ALIBI = "so this inbox will quietly re-date your email to January 2nd"
PUNCHLINE = "and we will never speak of either of us being here"

LINE = f"{OPENING}, {ALIBI}, {PUNCHLINE}."


def check(line: str) -> None:
    """Gate rules: one line, one sentence, 1-280 characters."""
    assert line.isascii(), "plain ASCII only"
    assert "\n" not in line, "one line"
    assert 1 <= len(line) <= 280, "gate length"
    assert line.endswith(".") and line.count(".") == 1, "one sentence"
    assert "out" in line and "New Year's Day" in line, "genuine holiday reply"
    assert line.index("re-date") < line.index("never speak"), "punchline last"


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back: the sandbox judges exactly these bytes, so fail
    # loudly here rather than ship a truncated or altered line.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == LINE + "\n", "entry.txt round-trip"


if __name__ == "__main__":
    main()
