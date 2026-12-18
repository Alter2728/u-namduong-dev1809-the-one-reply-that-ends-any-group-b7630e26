"""Group-chat referee entry.

Emits a single deadpan ruling to entry.txt under the output folder.
The ruling never picks a winner in the argument itself. Instead it
adjourns the thread on a snack condition nobody can object to, then
makes the classic passive-aggressive reply -- "fine" -- carry a
penalty: whoever sends it hosts the next gathering and apologizes
to the group photo. Silence suddenly becomes the cheapest move,
which is exactly how a heated thread actually ends.
"""

import os

REPLY = (
    "Motion to adjourn until someone brings snacks; the first person "
    "to reply 'fine' has to host and apologize to the group photo."
)
MAX_CHARS = 280
MAX_WORDS = 25


def check(reply):
    words = reply.split()
    if not reply.strip():
        raise ValueError("reply must not be blank")
    if len(reply) > MAX_CHARS:
        raise ValueError("reply exceeds the character gate")
    if len(words) > MAX_WORDS:
        raise ValueError("reply exceeds the word limit")
    if "\n" in reply:
        raise ValueError("reply must stay a single message")
    return len(reply), len(words)


def emit(reply):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(reply)
    return target


if __name__ == "__main__":
    chars, words = check(REPLY)
    emit(REPLY)
    print(f"wrote {chars} chars / {words} words")
