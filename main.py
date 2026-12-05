#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Deterministic, stdlib only, no network. Writes the poem to
/output/entry.txt (or $POEM_OUTPUT_DIR/entry.txt for local testing).
"""

import os
import pathlib

POEM = """Drafts

At 2 a.m. the screen was the only light in the room,
and my thumb hovered over your name like a held breath.

I typed it all: I miss you. I was wrong.
Come back. Forgive me. Please.

Then I watched the cursor blink,
a small heart beating in the dark,
and let backspace swallow every word,
one letter at a time, until the box was empty again.

The message never left. It lives there still,
folded in the drafts like a letter never posted,
a lighthouse with no shore to warn,
a door I knock on only in my sleep.

Some nights I open it just to read
what I almost said, and almost mean it still.
Some nights even the words are gone,
and all that's left is the cold light on my face,
and the silence where your reply would have been.
"""

def main() -> None:
    out_dir = pathlib.Path(os.environ.get("POEM_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(POEM, encoding="utf-8")

if __name__ == "__main__":
    main()
