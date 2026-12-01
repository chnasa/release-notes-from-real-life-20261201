"""Release Notes From Real Life (make.fun bounty).

Writes the entry text (64 characters) to /output/entry.txt. Deterministic:
no network, no clock, no randomness, no files outside the repo.
"""

import os

LINE = "Bug #214: desk plant died in June. Marked 'working as intended'."

# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-160 chars,
# not only white space, no trailing newline.
assert 1 <= len(LINE) <= 160
assert LINE.strip() == LINE
assert LINE.isascii()  # byte count equals char count


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # no trailing newline


if __name__ == "__main__":
    main()
