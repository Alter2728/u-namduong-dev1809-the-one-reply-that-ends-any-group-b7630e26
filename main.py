"""Entry for make.fun's "The One Reply That Ends Any Group-Chat Argument".

Writes one message of 25 words or fewer to entry.txt in the output
directory (1-280 characters), designed to end a heated group chat in
a single reply. The same bytes are written on every run.

The line works by changing the stakes instead of taking a side: a
mock-parliamentary motion to adjourn, a snack condition everyone can
agree on, and a trap -- the first person who replies "fine" (the most
passive-aggressive word in any group chat) has to host and apologize
to the group photo. Replying at all now costs more than stopping.
Re-verified before submit: 125 characters, 22 words, single message.
"""

import os

TEXT = (
    "Motion to adjourn until someone brings snacks; the first person "
    "to reply 'fine' has to host and apologize to the group photo."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert len(text.split()) <= 25, "entry must be 25 words or fewer"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
