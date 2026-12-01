"""Last Words at 1 Percent — entry writer.

Writes the competition entry line to entry.txt inside MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = (
    "Your boss asked if the report was ready. I had one letter left. "
    "I sent 'k'. He'll understand. He won't."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
