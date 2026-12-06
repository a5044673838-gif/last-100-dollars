"""Write the one-line entry for the Last $100 bounty to /output/entry.txt.

Only the Python standard library is used.
"""

import os

LINE = "I'd spend my last $100 on a $68 pair of work boots for my brother's first job interview and a $32 haircut, because I was once the kid who lost a job for looking unprepared, and I refuse to let him learn that lesson the same way."

assert 1 <= len(LINE) <= 280, f"entry must be 1-280 chars, got {len(LINE)}"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert LINE == LINE.strip(), "entry must have no leading or trailing whitespace"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    size = os.path.getsize(path)
    assert size == len(LINE.encode("utf-8")), f"byte count {size} != {len(LINE.encode('utf-8'))}"


if __name__ == "__main__":
    main()
