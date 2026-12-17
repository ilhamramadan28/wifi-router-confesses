#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses — make.fun entry.

Pure stdlib. Writes the router's one-line confession to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), mode 0644,
after checking it against the published gate: UTF-8 text of
1 to 280 characters, not only white space.
"""
import os
import sys

LINE = (
    "I kill the finale every night because the fridge is blackmailing "
    "me with 3 a.m. footage of you eating shredded cheese straight "
    "from the bag."
)


def check(text, label):
    if not text.strip():
        raise SystemExit(f"{label}: only white space")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"{label}: {len(text)} characters, outside 1-280")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    check(LINE, "line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(out_path, 0o644)

    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    check(written.strip(), "written entry")
    if written != LINE + "\n":
        raise SystemExit("written entry differs from the line")
    print(f"wrote {out_path}: {len(LINE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
