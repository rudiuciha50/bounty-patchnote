"""Entry for make.fun "Planet Earth v2.0 Patch Notes".

Writes one line to /output/entry.txt: a changelog entry for Planet Earth v2.0.

The judge is a dry tech editor with no patience for a joke that explains itself, so
it weighs: that it really is a patch note naming a change or a known issue, a real
laugh from a specific surprise, a sharp idea that recasts something true and mildly
annoying as a software change, a straight engineer's face, and a turn inside one
line.

So the note keeps the changelog's own furniture — the version, the verb, the issue
ID — and lets the last clause be the joke, with no wink anywhere before it.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
CHAR_CAP = 180

VERSION = "Planet Earth v2.0"
FIX = "Fixed: an item is now always in the last place you look."
ISSUE = "Known issue: you look everywhere before that."

BEATS = (VERSION, FIX, ISSUE)


def compose() -> str:
    """Version, the fix, then the known issue that quietly gives the game away."""
    return " ".join(b for b in BEATS if b).strip()


def main() -> None:
    line = compose()
    if not 0 < len(line) <= CHAR_CAP:
        raise SystemExit("outside the gate: %d chars" % len(line))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
