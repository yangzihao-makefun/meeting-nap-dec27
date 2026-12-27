# Waking up in a meeting demands an excuse delivered instantly,
# with the confidence of someone who was definitely listening.
# Tech language is the shield: nobody argues with "buffering",
# and "power-saving mode" explains the closed eyes as a feature.
# Q3 numbers give it a specific corporate flavour instead of a
# vague "the presentation", which is what a real culprit would
# blurt out while wiping drool off the conference table.
# The 160 character cap keeps it to one panicked breath.

import os

# Build the apology in the order it would be spoken: sorry
# first, denial second, ridiculous technical claim last.
apology = "Sorry — I was not asleep,"
claim = "I was buffering the Q3 numbers"
punchline = "and my face went into power-saving mode."
line = f"{apology} {claim} {punchline}"

# Guard the brief's limits before anything reaches the scorer.
assert len(line) <= 160, f"line is {len(line)} characters"
assert line.count("\n") == 0

# /output is the house convention for program entries.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(line + "\n")

print(line)

# Revision note: "resting my eyes" was the obvious first draft
# and every other entrant will use it. Buffering plus a face in
# power-saving mode is specific to this decade's meetings and
# gives the judge a picture, not just an excuse.
