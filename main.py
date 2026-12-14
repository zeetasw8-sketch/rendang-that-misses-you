"""Write the one-line home recipe entry for make.fun.

The competition gate accepts UTF-8 text of 1 to 200 characters in
entry.txt. This program writes exactly one such line: a named dish
plus the single trick that makes it taste like home.
"""

import os
from pathlib import Path

LINE = (
    "Mom's beef rendang: toast the grated coconut until it smells like "
    "caramelized smoke, then fry the beef in its own spiced oil until "
    "the sauce clings to it like it missed you."
)


MAX_CHARS = 200  # sealed gate: 1 to 200 characters, not only whitespace


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    )
    assert LINE.strip() == LINE, "no leading/trailing whitespace to waste"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # No trailing newline: the file is the line, byte for byte.
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)}/{MAX_CHARS} characters to {target}: {LINE}")


if __name__ == "__main__":
    main()
