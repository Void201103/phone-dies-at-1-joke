"""Phone Dies at 1% entry: writes one fixed, deterministic one-liner about
the moment a phone dies at 1% battery to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR). No network, no randomness, no wall clock:
both runs write the same bytes.

The line: the phone is the excuse for not talking to strangers, and
when it dies at 1% the shield is gone. Fresh angle against the feed:
no hostage negotiator, no bomb defusal, no autocorrect, no OTP, no
truncated "love y-" goodbye -- a concrete scene with a second beat
(the stranger I had been ignoring for twenty minutes). "Stuck with"
over "alone with": more colloquial, the trap feeling lands harder.
"""

import os

JOKE = "My phone died at 1% and took my excuse with it \u2014 it left me stuck with the stranger I'd been ignoring for twenty minutes."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
