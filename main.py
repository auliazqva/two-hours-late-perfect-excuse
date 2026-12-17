#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Task (make.fun API): one short text message -- the excuse fired off to
your boss after waking up 2 hours late -- under 25 words, judged
pairwise. This program writes exactly the chosen text to
/output/entry.txt (OUTPUT_PATH env override for local testing).

Workshop -- 16 candidates, scored 1-5 on humor (H), originality (O),
believability (B) and brevity (V). Stock excuses (alarm didn't go off,
traffic, sick, overslept, phone died) are penalised hard: in pairwise
judging the reader has seen them hundreds of times. A winning text
needs a specific visual cause, the speaker already taking action, and
a twist in the final words.

 #  H O B V  candidate
 1  5 4 3 4  Sorry -- my building's elevator trapped me with a man explaining crypto. I escaped at his floor. Running in now.
 2  4 4 4 5  Woke up in my work clothes holding my keys. Past me tried. Present me is sprinting.
 3  4 4 3 4  My neighbour's kid hid my shoes as a 'treasure hunt'. Found them in the freezer. On my way.
 4  3 2 4 4  I set five alarms. My cat learned to snooze the phone. Negotiations failed. En route, sorry.
 5  5 5 4 4  Dreamt I already sent this message and you replied 'ok'. Woke up to the real timeline. Sorry -- coming.
 6  4 3 4 4  My shower turned into a waterfall, plumber's here, I'm mopping in a suit. Joining the call now.
 7  3 2 4 4  Bus driver took us on his 'shortcut'. We toured three suburbs. I got off and ran.
 8  4 5 5 4  I was locked out by my own smart lock updating its firmware. It says 'almost done' since 7.
 9  4 5 2 4  Sorry, a pigeon moved into my balcony and now legally I think it's his apartment. Leaving now.
10  4 4 4 4  My toddler 'helped' by putting my laptop in the washing machine. It's drying. I'm coming in person.
11  4 5 3 4  Woke up to my Roomba wearing my badge and circling the door. Even it tried. Running now, sorry.
12  3 4 5 3  I helped an elderly neighbour carry groceries up six floors. She fed me soup. I lost track -- sorry, en route.
13  5 4 5 5  My alarm played, I answered it like a phone call, said 'hello?' and slept again. Sorry. Sprinting.
14  4 4 5 4  Power cut reset every clock in my flat to blinking 12:00. I trusted the microwave. Sorry -- coming.
15  4 3 5 5  Sorry -- I got dressed, made coffee, sat down... and woke up again. Second attempt underway.
16  3 3 4 4  A delivery guy needed a signature, then life advice. Twenty minutes. I'm already on the train, sorry.

Winner: #13, revised. Head-to-head: #8 (smart lock) is believable but
the speaker is passive and it reads as a tech complaint; #5 (dreamt
the text) has the best twist but feels like a joke *about* excuses
rather than a text you'd actually send. #13 is confessional, instantly
visualised, and every reader has half-done it. Revision added the
killer detail -- he *waited for a reply* -- three escalating polite
beats (answered / 'hello?' / waited) collapsing into 'fell asleep',
which also mechanically explains a full two hours, unlike traffic.
'Sprinting' was cut for the more believable 'On my way', and
'phone'/'back'/'now' were cut to land at 23 tokens even counting the
spaced em dash as a word -- safely under the 25 cap either way.
"""

import os
from pathlib import Path

LINE = (
    "Sorry — my alarm rang, I answered it like a call, "
    "said 'hello?', waited for a reply, and fell asleep. On my way."
)

MAX_WORDS = 24  # task cap: under 25 words


def main() -> None:
    words = LINE.split()
    assert LINE.strip(), "entry must not be only white space"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "one short text message, single line"
    assert 1 <= len(words) <= MAX_WORDS, f"entry is {len(words)} words, cap is under 25"
    assert len(words) == 23, "workshop winner is locked at 23 words; re-score before changing"
    assert LINE.startswith("Sorry") and LINE.endswith("way."), "boss-text shape: apology first, action last"
    LINE.encode("utf-8")  # gate text is UTF-8; fail here, not at scoring
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
