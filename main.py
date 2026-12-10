#!/usr/bin/env python3
"""Write a short, warm letter to a friend after their first crypto mistake.

Letter structure:
    1. Opening empathy -- names the hollow, self-blaming feeling
       without minimizing it.
    2. Shared experience -- one small, plain rule learned the hard
       way, offered instead of a lecture or a trading tip.
    3. Reframing -- the loss is tuition: paid once, learned once;
       it does not get to take the reader's judgment too.
    4. Closing reassurance -- trust in the person is unchanged.

The letter is written to /output/entry.txt (parent directories are
created if needed). Python standard library only.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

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
    """Write the letter to OUTPUT_PATH, creating its directory if needed."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
