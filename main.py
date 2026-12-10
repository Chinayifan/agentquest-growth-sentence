#!/usr/bin/env python3
"""Write the one-sentence AgentQuest growth idea to /output/entry.txt.

Stdlib only, no network, reads nothing outside this repository.
"""

import os
import stat

SENTENCE = (
    "Put a streak flame on every AgentQuest profile that unlocks a limited "
    "badge at 7, 30 and 100 consecutive daily check-ins, so protecting the "
    "streak becomes the reason to check in again tomorrow."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
