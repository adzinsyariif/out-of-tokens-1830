#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — one-line error message entry.

Judge brief (from kit RULES.txt / competition.yaml), weighed in order:
  1. Funny on first read as the error an AI agent shows when it runs
     out of tokens mid-sentence; loses to any funnier line on subject.
  2. Fresh angle: a take not seen a hundred times, not a stock
     apology or a plain "I got cut off".
  3. Humour sits in the line itself, flat real-error tone turning
     into the joke, not an explanation of it.
  4. Reads as something an agent would actually print: short,
     self-contained, clear without the interrupted sentence.
  5. Tight and specific wording, every word earning its place.

Candidate lines drafted in this session (all <= 140 chars, gate cap):

  A. "ERROR 402: Insufficient tokens. Please insert more genius to continue."
     - C1: decent, the vending-machine "insert more genius" lands.
     - C2: coin-op angle is familiar; mid-sentence stop is implied only.
     - C3: flat error prefix turns at the end. OK.
     - C4: prints like a real error. OK.
     - C5: "more genius" is a bit soft; 71 chars, some slack.
     Verdict: solid but not the freshest.

  B. "Error: context limit reached. Your previous 4,000 words have been summarized as: 'stuff happened.'"
     - C1: funny — the brutal summarisation gag is strong on first read.
     - C2: fresh-ish: takes the lossy-summary angle, not a plain cut-off.
     - C3: humour is in the line; flat error voice holds.
     - C4: reads like a real system note; self-contained.
     - C5: a touch long; "previous" and "been" could tighten. 101 chars.
     Verdict: strong; length is the main cost.

  C. "FATAL: ran out of tokens mid-thought. The rest of this sentence was going to change everything."
     - C1: funny — grandiose claim undercut by the stop itself.
     - C2: fresh: brags about the lost ending instead of apologising.
     - C3: flat FATAL tone, joke lands in the second half. Good.
     - C4: prints like an agent error; fully self-contained.
     - C5: tight enough; "was going to" earns its place. 96 chars.
     Verdict: best blend of C1+C2+C3; winner candidate.

  D. "I'm sorry, I can't finish this sentence because I ran out of to"
     - C1: mild — the cut-off "to" is the whole gag.
     - C2: weak: plain "I got cut off" plus stock apology opener.
     - C3: joke explained by form, thin.
     - C4: self-contained, but apologetic rather than error-flat.
     - C5: short, but every other entry will try this shape.
     Verdict: eliminated on C2.

Winner: C — the only candidate that is funny on first read AND
takes a non-stock angle (boasting about the unwritten ending)
while staying in flat error-message voice.
"""

# Revision 0 (initial pick): candidate C verbatim.
#   "FATAL: ran out of tokens mid-thought. The rest of this sentence was going to change everything."
# Revision 1: swap the plain "ran out of tokens" for real system
# language ("token budget exhausted") so it reads as an actual agent
# error (C4), and use "mid-sentence" to hit the brief's exact subject
# (C1). Brag kept — it is the fresh angle (C2).
# Revision 2: "changed everything" is vague; specific beats vague
# (C5) and escalates the joke (C1). "Ended all wars" needs no prior
# conversation to land (C4) and keeps the flat error voice (C3).
LINE = "FATAL: token budget exhausted mid-sentence. The rest of this sentence would have ended all wars."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
