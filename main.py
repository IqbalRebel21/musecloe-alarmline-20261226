#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock.

Strategy, following the published judge brief in its own order:
1. The line must be spoken TO the alarm clock by someone refusing to rise.
2. It needs a specific half-asleep bargain, threat, or lie -- snooze math,
   a fake promise, or negotiating with tomorrow-you / blaming yesterday-you.
3. Anyone who has hit snooze should feel caught immediately.
4. Deadpan, sleepy voice: no winking, no stage directions, no exclamation.
5. Compact and clean, no explanation attached, punch in the last words.

The program drafts candidates from genuinely different strategies, scores
each against those five criteria (weighted in the judge's order), plays
every pair head-to-head the way the pairwise judge does, and writes the
winner to entry.txt after a hard gate check (one line, 1-160 characters).
Deterministic, standard library only.
"""

import os
import re
import sys

# Each candidate: (strategy, line). First ideas everyone has -- a generic
# "five more minutes, I'm tired" with no twist -- are deliberately absent;
# every draft carries a specific bargain plus a second turn.
CANDIDATES = [
    ("snooze-math + placement lie",
     "Nine more minutes and tomorrow I'll put you across the room, "
     "not under my pillow like yesterday-me did."),
    ("tomorrow-me escalation",
     "Okay, nine more minutes and tomorrow-me will get up at five, "
     "exercise, and stop blaming you for yesterday-me's lies."),
    ("motivational stranger",
     "Snooze once and I'll stop setting you for 5 a.m. like some "
     "motivational stranger lives here."),
    ("yesterday-me is the liar",
     "If you shut up now, I'll get up at six tomorrow like the liar "
     "who set you last night."),
    ("pretending together",
     "Shh, we're both pretending I didn't set you for a run "
     "I'm already not going on."),
    ("legally dead",
     "Okay, you win at seven -- until then I'm legally dead "
     "and you're disturbing a corpse."),
    ("fake emergency",
     "Nine minutes, please, my boss thinks I'm already in traffic "
     "and I'd hate to make him right."),
    ("coffee bribe",
     "Snooze now and tomorrow you can wake me with coffee "
     "instead of whatever this noise is."),
    ("gym bag witness",
     "Just nine minutes -- tomorrow-me will use the gym bag "
     "yesterday-me packed by the door like a stranger."),
    ("hostage negotiation",
     "Snooze once and tomorrow I'll rise when you ring, "
     "not negotiate like a hostage with a button."),
    ("song-length lie",
     "Just till this song ends, then I'll get up and blame "
     "yesterday-me for setting you."),
    ("both of us lying",
     "Nine more minutes and I'll tell my boss we both tried, "
     "which is more than yesterday-me did."),
]

# Polish round: the first ranking showed the tomorrow-me/yesterday-me
# bargain winning on structure but with no concrete detail to catch the
# reader (caught=0), while the pillow line caught readers but bargained
# weakly. These variants merge both strengths and are re-judged in the
# same pairwise pool, so the merge has to earn the win, not inherit it.
POLISH = [
    ("polish: placement bargain + pillow verdict",
     "Nine more minutes and tomorrow-me will put you across the room, "
     "yesterday-me hid you under my pillow and called that a plan."),
    ("polish: placement bargain, pillow last",
     "Okay, nine more minutes: tomorrow-me puts you across the room, "
     "unlike yesterday-me, who hid you under my pillow."),
    ("polish: tomorrow-me promises, concrete ending",
     "Okay, nine more minutes and tomorrow-me will get up at five "
     "and leave you across the room, not under my pillow."),
    ("polish: stranger who set it",
     "Nine more minutes and tomorrow-me will stop setting you for five "
     "like a stranger who has never met yesterday-me."),
    ("polish: boss lie + pillow",
     "Nine more minutes, please -- tomorrow-me will tell my boss "
     "you rang at five, and yesterday-me hid you under my pillow."),
]

# --- Scoring against the judge brief, in its order -----------------------

# Criterion 2 markers: a specific bargain / threat / lie.
BARGAIN = re.compile(
    r"\b(nine|five|six|seven|once|tomorrow|yesterday|if you|snooze|"
    r"shut up|just till|please)\b", re.I)
# Criterion 3 markers: concrete snooze-life details that catch the reader.
CAUGHT = re.compile(
    r"(pillow|across the room|5 a\.m\.|gym bag|by the door|boss|"
    r"traffic|coffee|song ends|run|button|last night|hid you)", re.I)
# The second turn: a judgement on the half-asleep self, landing late.
TURN = re.compile(
    r"(called that a plan|like a stranger|the liar|legally dead|"
    r"never met|more than yesterday-me did)", re.I)
# Words that can carry the punch when they land last.
PUNCH_LAST = {
    "pillow", "lies", "here", "night", "corpse", "right", "stranger",
    "button", "did", "on", "is", "plan",
}
# Criterion 4 violations: winking / stage directions / shouting.
WINK = re.compile(r"(!|\(|\*|haha|lol|just kidding|get it)", re.I)
# Generic first ideas the brief explicitly refuses to reward.
GENERIC = re.compile(
    r"\b(i'?m (so )?tired|need more sleep|morning person|"
    r"rise and shine|carpe diem)\b", re.I)


def score(line):
    """Return (total, per-criterion dict) weighted in the judge's order."""
    words = line.split()
    last = re.sub(r"[^a-z']", "", words[-1].lower()) if words else ""

    # 1. Spoken to the alarm clock, refusing to get up (heaviest).
    to_alarm = 0
    if re.search(r"\byou\b|\byour\b", line, re.I):
        to_alarm += 3
    if re.search(r"\b(snooze|shut up|shh|nine|minutes|set you|ring)\b",
                 line, re.I):
        to_alarm += 3
    if re.search(r"\b(tomorrow|yesterday-me|tomorrow-me)\b", line, re.I):
        to_alarm += 1  # the refusal is being postponed, not accepted

    # 2. Specific bargain, threat, or lie only a half-asleep person makes.
    bargain = min(len(BARGAIN.findall(line)), 4)
    if re.search(r"\b(nine|five) (more )?minutes\b", line, re.I):
        bargain += 2  # real snooze math, not a vague "a bit longer"
    if "tomorrow-me" in line and "yesterday-me" in line:
        bargain += 2  # negotiating with one self, blaming the other

    # 3. Anyone who has hit snooze feels caught immediately; a late
    # second turn judging the sleeper deepens the catch.
    caught = min(len(CAUGHT.findall(line)) * 2, 6)
    if TURN.search(line):
        caught += 2

    # 4. Deadpan sleepy voice, no winking or stage directions. The brief
    # rewards the absence of performance, not any particular opener.
    voice = 4
    if WINK.search(line):
        voice -= 4

    # 5. Compact and clean; punch in the final words.
    compact = 4
    if len(words) > 22:
        compact -= 2
    if len(words) < 9:
        compact -= 1
    if last in PUNCH_LAST:
        compact += 2

    penalty = 6 if GENERIC.search(line) else 0
    parts = {
        "to_alarm": to_alarm, "bargain": bargain, "caught": caught,
        "voice": voice, "compact": compact, "penalty": -penalty,
    }
    # Judge order as weights: earlier criteria decide first.
    total = (to_alarm * 5 + bargain * 4 + caught * 3
             + voice * 2 + compact - penalty)
    return total, parts


def pairwise(candidates):
    """Play every pair head-to-head; return win counts per candidate."""
    scored = [(score(line)[0], strategy, line)
              for strategy, line in candidates]
    wins = [0.0] * len(scored)
    for i in range(len(scored)):
        for j in range(len(scored)):
            if i == j:
                continue
            if scored[i][0] > scored[j][0]:
                wins[i] += 1
            elif scored[i][0] == scored[j][0]:
                wins[i] += 0.5
    ranked = sorted(zip(wins, scored), key=lambda pair: (-pair[0],
                                                         -pair[1][0],
                                                         len(pair[1][2])))
    return ranked


def gate(line):
    """The sealed gate: UTF-8, one line, 1-160 characters, not blank."""
    assert line == line.strip(), "leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert 1 <= len(line) <= 160, f"length {len(line)} outside 1-160"
    line.encode("utf-8")  # raises if not encodable
    assert line.strip(), "blank entry"
    return True


def main():
    ranked = pairwise(CANDIDATES + POLISH)
    for wins, (total, strategy, line) in ranked:
        _, parts = score(line)
        print(f"{wins:5.1f} wins  score={total:3d}  {parts}  "
              f"[{strategy}] {line}", file=sys.stderr)

    winner = ranked[0][1][2]
    gate(winner)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(winner + "\n")
    except OSError:
        # Local run without a writable /output: fall back beside the script.
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(winner + "\n")

    print(winner)
    print(f"wrote {out_path} ({len(winner)} chars)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
