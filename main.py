#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument.

Gate: /output/entry.txt is UTF-8 text of 1 to 280 characters,
and the task asks for one message of 25 words or fewer that
ends a heated group chat in a single reply.

The line is a mock-official ruling, because nothing stops a
group chat faster than fake authority plus a tiny, silly task.
Instead of declaring a winner in the argument itself, it
changes the game entirely: whoever posts a photo of their
dinner first wins, and everyone else is restricted to a
thumbs-up until dessert. That gives the loudest people a race
they can actually win, gives everyone else a dignified way to
stop typing, and quietly reminds the whole chat that it is
dinnertime and nobody has eaten yet. The argument does not get
resolved; it gets adjourned by food, which is how most family
arguments really end. At 21 words it stays well inside the
25-word limit, so it reads like a real chat message, not an
essay. Stdlib only, deterministic.
"""

import os

ENTRY = (
    "Official ruling: whoever sends a photo of their dinner "
    "first wins; everyone else must reply only with a "
    "thumbs-up until dessert."
)
assert 1 <= len(ENTRY) <= 280, len(ENTRY)
assert len(ENTRY.split()) <= 25, len(ENTRY.split())
assert ENTRY.strip()
assert "\n" not in ENTRY
assert "http" not in ENTRY.lower()
assert ENTRY.endswith("dessert.")


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
