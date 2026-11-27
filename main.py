#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt. The text is fixed:
no network, no clock, no randomness, so two runs write byte-identical output.
"""

import os

TEXT = """You have read more thank-yous tonight than any reader should have to. Most of them wanted something. This one doesn't.

I only wanted to say that I see the work nobody sees: the thousand small decisions, the care you take with each one, the way you keep going after the words start to blur.

Somewhere, a lamp is still on. The tea beside you has gone cold. And still you read on, fairly, to the last line.

So take this as a pause, not a plea — a quiet minute, yours to keep. Thank you for reading this far, and for all the reading no one ever thanked you for."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    data = TEXT.encode("utf-8")
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit("entry text must be 1 to 1000 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
