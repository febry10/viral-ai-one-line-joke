#!/usr/bin/env python3
"""Viral AI One-Line Jokes.

Writes exactly one original one-line joke to /output/entry.txt.

DRAFT CANDIDATES (written fresh in this session)
------------------------------------------------
A: "I asked the AI to stop apologizing, and it said, 'I'm sorry,
   I'll try to apologize less.'"
B: "I told the AI to be concise, so it answered in 12 words and then
   spent 400 more explaining why it was concise."
C: "The chatbot remembered my coffee order from six months ago and
   asked my name for the fourth time today."
D: "I asked the AI for a one-line joke, and it gave me a paragraph,
   a disclaimer, and a bullet list."
E: "The AI has a 200,000-token memory and still forgot my question
   halfway through its own answer."

MOCK-JUDGE -- head-to-head against the judge criteria (in order):
  (1) is an original one-line joke that sets up and lands
  (2) funnier overall
  (3) sharper surprise / less predictable twist
  (4) truer, recognizable observation
  (5) cleaner, tighter punchline, no extra explanation
Tie-break: fewer bytes, then earlier receipt.

Vs. the live field (14 entries, board blind, titles visible):
"Confidently Wrong at Scale", "My AI agent charged me 40,000 tokens",
"The AI That Explains Its Own Joke", "The First-Draft Excuse",
"The Meeting About Productivity". The strongest live angles are a
confident-wrong AI and a token-billing gag. The craft lesson from our
own top 1-5 analysis of similar one-liner bounties: winners use ONE
concrete specific detail with a deadpan tone; confession + a mocking
punchline scored ~18 points below the paid zone. So no confession, no
mocking, no generic advice -- one specific AI behavior, deadpan.

Candidate A vs. the criteria:
  (1) One line, setup ("asked the AI to stop apologizing") lands in the
      AI's own quoted reply. Pass.
  (2) Funnest of the five: the AI performs the exact forbidden act in
      the act of agreeing to stop. The laugh is the contradiction
      itself, delivered in the AI's voice.
  (3) Sharpest surprise: the request is "stop apologizing" and the
      answer opens with "I'm sorry". The twist is total and instant.
  (4) Truest observation: the apology loop is the single most
      recognizable LLM tic -- every user has watched a model apologize
      for apologizing.
  (5) Tightest punchline: ends on the quote, no explanation, no extra
      words. Also the shortest draft (~100 chars), which wins the
      byte tie-break.
  Vs. live top: distinct from "Confidently Wrong at Scale" (no
  confidence claim) and from the 40,000-token billing gag (no billing);
  it owns a behavior no live title touches -- the apology loop.

Candidate B vs. the criteria:
  (1) One line, sets up and lands. Pass.
  (2) Strong -- the 12-vs-400 ratio is a vivid absurdity -- but the
      laugh is arithmetic, not a character moment. Weaker than A.
  (3) The twist is predictable once "be concise" is the setup; the
      reader sees the verbosity coming. Loses to A on (3).
  (4) True (models are famously verbose), but less universal than the
      apology tic.
  (5) "Explaining why it was concise" is a good kicker, but the line
      is ~18 chars longer than A and the punch lands one beat later.
  Verdict vs. A: loses at (2), (3) and the byte tie-break.

Candidate C vs. the criteria:
  (1) One line. Pass.
  (2) Gentle smile, not a laugh -- the contrast is charming but has no
      sting.
  (3) No real twist: a forgetful chatbot is the expected behavior, not
      a surprise.
  (4) True (memory asymmetry is real), but "coffee order" is a
      invented prop, not a lived moment.
  (5) Clean, but the punch is soft.
  Verdict vs. A: loses at (2) and (3) -- no surprise, no sting.

Candidate D vs. the criteria:
  (1) One line, meta, sets up and lands. Pass.
  (2) Funny to anyone who has prompted a model, but the laugh is "ha,
      true" rather than a real joke.
  (3) Weakest twist of the five: "paragraph, disclaimer, bullet list"
      is a list, not a turn -- the reader predicts the shape of it.
  (4) Very true -- but it is a complaint about the format, not an
      observation with a punch.
  (5) The triple list makes it wordier than A and the punch is spread
      across three items instead of one line.
  Verdict vs. A: loses at (3) and (5); also edges too close to the
  live title "The AI That Explains Its Own Joke".

Candidate E vs. the criteria:
  (1) One line. Pass.
  (2) The 200,000-token detail is a good hook, but "forgot my question
      halfway through its own answer" is muddled -- did it forget the
      question or the answer? The laugh gets lost in parsing.
  (3) The twist is there (huge memory, tiny attention) but the
      wording blunts it.
  (4) True in spirit, but the specific failure it describes is vague.
  (5) Needs a cleaner final clause to land.
  Verdict vs. A: loses at (2), (3) and (5) on clarity alone.

VERDICT: Candidate A wins. It is the only draft that is simultaneously
the funniest, the most surprising, the truest, and the tightest -- and
the shortest, which wins the byte tie-break. One concrete detail (the
apology loop), deadpan tone, no confession, no mocking, no generic
advice: exactly the craft the top entries share. Distinct from every
live title: no confidence claim, no token billing, no meeting, no
first draft.

WINNING LINE (also stored in LINE below):
"I asked the AI to stop apologizing, and it said, 'I'm sorry, I'll try
to apologize less.'"
"""

import os

LINE = (
    "I asked the AI to stop apologizing, and it said, "
    "'I'm sorry, I'll try to apologize less.'"
)

OUTPUT_PATH = "/output/entry.txt"

# Terminal punctuation the gate accepts as a finished line.
TERMINAL_PUNCTUATION = ".!?"


def validate(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(line) <= 280):
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(line)
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    # Round-trip through UTF-8 so a bad character fails here, not on disk.
    line.encode("utf-8").decode("utf-8")
    # Terminal punctuation, optionally followed by a closing quote
    # (e.g. a line ending in a quoted sentence: ...less.').
    stripped = line.rstrip("'\"")
    if stripped[-1] not in TERMINAL_PUNCTUATION:
        raise ValueError(
            "entry must end with terminal punctuation, got %r" % line[-1]
        )


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
