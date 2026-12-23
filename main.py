#!/usr/bin/env python3
"""
Per My Last Refill -- a small note on an empty mug at three.

The afternoon has a particular texture that mornings never manage.
By three o'clock the desk has collected its small archaeology:
a sticky note curling at one corner, a pen that stopped working
sometime around eleven, and a mug whose last sip is only a memory.
The mug does not accuse anyone. It simply sits there, empty,
holding the shape of a promise that was kept earlier and spent.
That emptiness is information, and the joke treats it as a message.

Imagine the mug could text. It would not send poetry.
It would send something practical, slightly bureaucratic,
the way every service in modern life now speaks to us.
A password reset is the perfect dialect for that moment,
because being tired at three feels exactly like being locked out.
Morning-you had credentials: focus, patience, a working memory.
Afternoon-you has forgotten all of them and stands at the login
screen of the rest of the day, squinting at a blinking cursor.

The refill becomes the reset code, which is funny because
it is also literally true in the economy of an office kitchen.
One refill, entered correctly, unlocks the person who can
finish the spreadsheet, answer the thread, and be civil in
the meeting that somebody scheduled at the worst possible hour.
No refill, no access. The system is unforgiving and oddly fair.

Then there is the expiry clause, the sharpest part of the line.
The code expires when the emails start with a certain phrase,
that clipped, frosty opener everyone recognises instantly.
It marks the exact moment caffeine stops being a beverage
and becomes a diplomatic intervention. Before that phrase,
you are merely tired. After it, you are a risk to the thread.
The mug knows this. The mug has seen things. The mug has
been present for drafts that should never have been sent.

Structurally the line works because three clocks run at once.
There is the clock on the wall saying three in the afternoon.
There is the clock on the reset code, quietly counting down.
And there is the social clock of the inbox, where politeness
has a half-life and everyone can hear it ticking. The mug
sits at the intersection of all three, empty and eloquent.

I like that the mug is not needy in this telling. It does not
beg, and it does not guilt anyone about the morning coffee.
It issues a procedure. Enter one refill. That is the whole
support ticket. There is something deeply relatable about
an object that understands the fix is small, warm, and near,
while the consequences of skipping it are large and written
in a tone that copies in your manager for no good reason.

The title borrows the same corporate frost and thaws it.
Per my last refill suggests a previous message in a chain
nobody wants to reopen, except the chain is with yourself,
and the attachment is a second cup. It frames the afternoon
as correspondence between two versions of one person who
share a desk, a mug, and an increasingly formal relationship.

This program does one plain thing on purpose. It holds the
exact line, writes it to entry.txt inside the output folder
named by the environment, and prints it for a human reader.
No decoration is added to the file, because the line should
arrive exactly as written, punctuation and all, the way a
reset code arrives: copy it precisely or it does not work.
That small fidelity is the whole craft of the entry here.
And if the refill works, afternoon-you logs back in quietly,
as if the lockout never happened and the mug never texted.
"""

import os

TEXT = "Password reset from your mug at 3: to unlock afternoon-you, enter one refill. Code expires when your emails start with 'per my last'."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
