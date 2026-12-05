"""A Poem for the Last Message You Never Sent.

Writes one poem (under 1000 characters) to /output/entry.txt:
the message typed at 2 a.m. and deleted, the apology that never
left drafts. First-person deadpan, concrete numbers, and the
meaning flips in the last lines. Deterministic, standard library
only, no network.
"""

import os

POEM = """At 2:14 a.m. I typed it out, all 214 characters,
then watched the cursor blink for eleven minutes
before I deleted every word but the first three.

It said I was sorry. It said I missed you.
It said the plant you left is still alive, somehow,
watered every Sunday, named after your bad jokes.

I never sent it. The drafts folder keeps it anyway,
filed between a grocery list and a dentist reminder,
the most honest thing I own, unsent.

This morning I typed it again, shorter this time.
Two words. Then I put the phone down, screen up,
and let the battery die at 3 percent, like it knew."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM + "\n")


if __name__ == "__main__":
    main()
