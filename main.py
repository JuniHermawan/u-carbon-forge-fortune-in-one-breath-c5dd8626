#!/usr/bin/env python3
"""Fortune in One Breath (make.fun).

Writes one line -- the fortune a person living in 2026 would keep in a
wallet -- to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Version history:
  v1 (2026-12-01): first version. Pick: "The feed will still be there
  tomorrow; the hour you give it will not." -- 72 chars. Chosen after
  hand-rubric scoring of 4 fresh candidates against the judge's brief
  (in order: real fortune for a 2026 reader, wise, memorable, speaks
  to screens/speed/uncertainty, generous counsel). It beat the
  attention-as-currency line (clever but not a fortune's voice), the
  "people in the next room" line (warm but could be any era), and the
  "tomorrow's news" line (narrower, looser rhythm).
  v2 (2026-12-01): strengthened the second clause: "never comes back"
  instead of "will not" -- the loss is now irreversible, which is the
  wisdom, and the parallel "will still be there / never comes back"
  gives the line its rhythm. 77 chars, verified by len().
  v3 (2026-12-01): tried "The feed will wait until tomorrow; the hour
  you give it will not wait for you." -- 79 chars, rejected: "wait"
  repeats and the second clause sprawls; v2 stays tighter.
  v4 (2026-12-01): FINAL, v2 kept. Head-to-head vs v3: v2 wins on
  memorable (clean parallel) and on generous counsel (no scolding,
  just the trade stated plainly).

Standard library only. Deterministic: fixed text, no randomness, no
network, no clock, no environment dependence beyond the output dir.
"""

import os

ENTRY = "The feed will still be there tomorrow; the hour you give it never comes back."

MAX_CHARS = 80


def main() -> int:
    # Gate self-check, mirroring the sealed scorer: UTF-8 text of
    # 1 to 80 characters, not only white space, exactly one sentence.
    text = ENTRY
    assert isinstance(text, str)
    assert 1 <= len(text) <= MAX_CHARS, "entry length %d" % len(text)
    assert text.strip(), "entry is only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry has leading/trailing white space"
    assert all(ord(ch) >= 0x20 for ch in text), "entry has control chars"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("wrote %s (%d chars)" % (out_path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
