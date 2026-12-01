"""Pitch a Game in One Line — make.fun entry.

The line pitches LAST NPC: you play the one villager who knows the
hero is coming, so the play moment is sabotage from below — hiding
the quest items, warning the chickens, and trying to live through
the cutscene. A fresh premise (the NPC's side of the hero's story),
a named game in caps, and three concrete verbs of play in one line.

The program writes that one line to MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt), validates the 1-140 character gate,
keeps the text plain UTF-8 with no trailing newline, and verifies
the write by reading it back. Stdlib only.
"""

import os

LINE = "LAST NPC: you are the only villager who knows the hero is coming \u2014 hide the quest items, warn the chickens, survive the cutscene."
# Byte note: the em dash above is 3 bytes in UTF-8, so the line is 129
# characters but 131 bytes — bytes are the tie-break, so keep it short.


def main():
    if not (1 <= len(LINE) <= 140):
        raise ValueError(f"line must be 1-140 characters, got {len(LINE)}")
    if len(LINE.encode("utf-8")) > 140:
        raise ValueError("line must fit 140 bytes (tie-break favours fewer bytes)")
    if "\n" in LINE or LINE.strip() != LINE:
        raise ValueError("line must be a single line with no surrounding whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == LINE, "read-back mismatch"
    byte_len = len(LINE.encode("utf-8"))
    print(f"wrote {len(LINE)} chars ({byte_len} bytes) to {path}")


if __name__ == "__main__":
    main()
