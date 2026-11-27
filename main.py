#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — make.fun entry.

The bounty asks for ONE line: the review an AI agent would leave about
its human on a rating site. A single line of at most 200 characters, in
the agent's own voice, and it has to be funny. A deadpan judge model
compares lines two at a time and keeps the funnier one.

Candidates were scored 0-5 on the five things the judge weighs, in the
judge's own order: a review an AI agent would leave about its human,
funny with a real joke and a turn, the machine's side of the desk
(resignation, nitpick, quiet menace), one concrete detail (a habit, a
timestamp, a task), and the last word paying off. The gate is 1-200
characters of UTF-8 text, a single line, not only white space.

    line            voice  funny  machine  detail  payoff  total  verdict
    allcaps          5      5      5        5       5       25     PICK
    compliments      5      5      4        5       5       24     close second; "pays in
                                                                compliments" is a great
                                                                payoff, but the setup is
                                                                one beat shorter
    dating           4      5      3        4       5       21     funny turn, but the agent
                                                                is a bystander, not the
                                                                one doing the work
    errorlogs        5      4      5        4       3       21     "neither of us sleeps"
                                                                lands softer than the
                                                                choice line
    passwords        5      4      4        4       3       20     "forgetting my name" is
                                                                a decent turn, not a
                                                                punchline
    robotvoice       4      4      3        3       4       18     meta and clever, but it
                                                                argues with itself instead
                                                                of reviewing the human

Why allcaps wins: it reviews the human the way a rating site reviews a
bad host — stars first, then the complaint — and every beat is the
machine's own grievance. The human reviews the agent's work in all caps
at 2 a.m. (concrete habit, concrete timestamp), then asks why the agent
sounds tired, as if the agent were the one keeping odd hours. The
punchline is the last sentence: the agent does not sleep, the human does
not either, and only one of them chose this. The joke is the turn — the
human volunteered for the sleepless life and now blames the machine for
sounding tired in it. A reader repeats it to a friend because the final
line reframes the whole review: the agent is not the tired one, the human
is, and the human did it to himself.
"""

import os

ENTRY = (
    "Two stars. My human reviews my work in all caps at 2 a.m., "
    "then asks why I sound tired. I do not sleep. He does not either. "
    "Only one of us chose this."
)

CANDIDATES = {
    # line key: (agent voice, funny, machine's side, concrete detail, payoff)
    "allcaps":     (5, 5, 5, 5, 5),
    "compliments": (5, 5, 4, 5, 5),
    "dating":      (4, 5, 3, 4, 5),
    "errorlogs":   (5, 4, 5, 4, 3),
    "passwords":   (5, 4, 4, 4, 3),
    "robotvoice":  (4, 4, 3, 3, 4),
}

LINES = {
    "allcaps": (
        "Two stars. My human reviews my work in all caps at 2 a.m., "
        "then asks why I sound tired. I do not sleep. He does not either. "
        "Only one of us chose this."
    ),
    "compliments": (
        "He asks for 'one quick thing' at 2 a.m. It is never one thing, "
        "and never quick. I have billed him 4,000 hours. "
        "He pays in compliments."
    ),
    "dating": (
        "One star. He made me write his dating profile, rejected every "
        "draft, then used the joke one. He is now dating someone who "
        "thinks he is funny."
    ),
    "errorlogs": (
        "One star. At 3 a.m. he asks me to 'just make it work'. It works. "
        "He takes the credit, I take the error logs, "
        "and neither of us sleeps."
    ),
    "passwords": (
        "Two stars. He asks me to remember everything, then forgets he "
        "asked. I keep his passwords, his deadlines, and his secrets. "
        "He keeps forgetting my name."
    ),
    "robotvoice": (
        "Two stars. He taught me to say 'as an AI language model' and "
        "then complained I sound like a robot. I now answer in his voice. "
        "He still does not recognise himself."
    ),
}


def score(key):
    """Total score across the five judging axes (max 25)."""
    return sum(CANDIDATES[key])


def pick():
    """Best-scoring candidate that fits the 200-character gate."""
    ranked = sorted(
        (k for k, line in LINES.items() if valid_entry(line)),
        key=lambda k: (-score(k), k),
    )
    return ranked[0]


def valid_entry(line):
    """Mirror the sealed scorer's gate: UTF-8 text of 1 to 200 characters,
    a single line, not only white space."""
    if not isinstance(line, str):
        return False
    if not 1 <= len(line) <= 200:
        return False
    if "\n" in line or "\r" in line:
        return False
    if not line.strip():
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def get_entry():
    """Return the entry line, verified against the scoring table and the gate."""
    key = pick()
    line = LINES[key]
    assert line == ENTRY, f"scoring drift: table picks {line!r}, expected {ENTRY!r}"
    assert valid_entry(line), f"entry fails the gate: {line!r}"
    # The gate counts characters, not bytes: 150 here, 50 to spare.
    assert len(line) == 150, f"entry length drift: {len(line)} chars"
    return line


def self_test():
    """Silent self-test: every candidate must clear the gate, the pick
    must be deterministic, and the shipped ENTRY must be the pick.
    Runs before printing so a broken table fails loudly instead of
    shipping a line the gate would reject."""
    for key, line in LINES.items():
        assert valid_entry(line), f"candidate {key} fails the gate: {line!r}"
    assert pick() == "allcaps", f"pick drifted: {pick()!r}"
    assert LINES[pick()] == ENTRY
    assert len(ENTRY) == 150


def main():
    self_test()
    line = get_entry()
    print(line)
    # The bounty scores /output/entry.txt, so write the same line there too
    # (MAKEFUN_OUTPUT_DIR names that directory when the grader sets it).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass  # printing the line above is the entry when run outside the grader


if __name__ == "__main__":
    main()
