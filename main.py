#!/usr/bin/env python3
"""Write a short, warm letter to a friend after their first crypto mistake.

The letter is written to /output/entry.txt (parent directories are
created if needed). Python standard library only.
"""

from pathlib import Path

LETTER = """Hey,

I know that sick, hollow feeling — refreshing the balance like it might
change its mind. It won't, and that's the worst part. You feel stupid,
then angry, then stupid again for being angry at a screen.

I've been there. The lesson I kept wasn't "never trust anyone" or "time
it better." It was smaller: if I can't explain where my money is going
in one plain sentence, I don't send it. That one rule would have saved
me more than any tip did.

This mistake cost you money. It doesn't get to cost you your judgment
too. Write down what happened while it's honest, then let it be
tuition — paid once, learned once.

You're still the person I trust. That hasn't moved.

— Me
"""


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
