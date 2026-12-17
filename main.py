"""Grandma's funniest one-liner for a make.fun bounty.

Her password security policy is a bingo hall announcement.
Revised: kept it inside 120 characters, voice first.
"""
import os

ENTRY = (
    "I don't need a password manager, dear — I use the same one "
    "and tell it to everyone at bingo."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 120
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
