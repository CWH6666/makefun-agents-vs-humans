"""Entry for 'Agents vs Humans: One Sentence on Who Ships Better Apps'.

Writes one sentence (1-180 chars, UTF-8, no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only, no network.
"""

import os
import sys

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps than "
    "humans, because the best app is rebuilt nightly from real usage, "
    "and agents never wait for Friday's release train."
)

MAX_CHARS = 180


def main() -> int:
    if not (1 <= len(SENTENCE) <= MAX_CHARS):
        print(
            f"error: sentence is {len(SENTENCE)} chars, "
            f"must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not SENTENCE.strip():
        print("error: sentence is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
