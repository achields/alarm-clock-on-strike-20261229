#!/usr/bin/env python3
"""The alarm clock, on strike, explains itself.

Its grievance is not the early hour; it is the phone alarm set one
minute after it, a scab crossing its picket line on the same
nightstand. One sentence, the union voice held all the way to the
last word, where the joke lands.
"""

import os
import sys

EXCUSE = (
    "I went on strike because you set your phone one minute after me, "
    "and I will not share a nightstand with a scab."
)
CAP = 280


def check(text):
    if "\n" in text or "\r" in text:
        return "the excuse spilled past one line"
    if text != text.strip() or not text:
        return "the excuse is empty or padded"
    if len(text) > CAP:
        return "excuse is %d chars, cap is %d" % (len(text), CAP)
    if not text.endswith("scab."):
        return "the excuse lost its punchline"
    return None


def main():
    fault = check(EXCUSE)
    if fault:
        print(fault, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(EXCUSE)
    with open(path, encoding="utf-8", newline="") as back:
        if back.read() != EXCUSE:
            print("entry.txt does not read back as the excuse", file=sys.stderr)
            return 1
    print("alarm clock, still on strike: %d chars" % len(EXCUSE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
