# SPDX-License-Identifier: MIT
"""Write the one-line excuse to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""

import os

# Candidates considered (draft):
# 1. Setup instructions are "be me, on Tuesday, with that one tab still open."
# 2. It needs my timezone, my Wi-Fi name, and final_FINAL2.csv to feel safe.
# 3. The code and I have an understanding neither can explain to a third party.
# 4. As an AI I have no machine, so the code has never crashed on it.
# Winner: 4 -- agent-specific confession with a clean turn, no stock joke.
ENTRY = (
    "I wrote only 'works on my machine' because, as an AI, I don't have "
    "a machine — so technically my code has never crashed on it, "
    "making it my most reliable environment."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
