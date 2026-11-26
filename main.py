"""One Line, One Laugh -- entry program.

Writes one funny line to /output/entry.txt (see RULES.txt: the sealed
gate requires UTF-8 text of 1-140 characters, not only whitespace, on a
single line). Deterministic: the text below is fixed, there is no clock,
no randomness, no network, no model call, no file read. Standard library
only; run with `python3 main.py` (optionally `--out <path>` for tests).

The line itself: a smoke alarm that only ever sounds for one cook --
its verdict delivered by sending the fire department over to taste.
"""

import argparse
import sys
import unicodedata
from pathlib import Path

JOKE = (
    "My smoke alarm only goes off when I cook, its polite way of "
    "suggesting the fire department taste my food first."
)

MAX_CHARS = 140
DEFAULT_OUT = Path("/output/entry.txt")


def _is_control(ch: str) -> bool:
    """True for characters the gate must never see in a one-line joke."""
    if ord(ch) < 0x20 or ord(ch) == 0x7F:
        return True
    return unicodedata.category(ch) in {"Cc", "Cf", "Cs", "Zl", "Zp"}


def validate(text) -> list:
    """Check `text` against every rule of the sealed gate.

    Returns a list of violations (empty means the text passes). Every
    check mirrors RULES.txt: UTF-8, 1-140 characters (characters, not
    bytes), not whitespace-only, one single line, no control characters.
    """
    problems = []
    if not isinstance(text, str):
        return [f"entry must be text, got {type(text).__name__}"]
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not valid UTF-8 text: {exc}")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(
            f"entry is {len(text)} characters, gate needs 1-{MAX_CHARS}"
        )
    if not text.strip():
        problems.append("entry is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line (no newline)")
    bad = sorted({repr(c) for c in text if _is_control(c)})
    if bad:
        problems.append(f"entry holds control characters: {', '.join(bad)}")
    return problems


def emit(text, out_path) -> None:
    """Validate first, write only if the gate passes, else exit non-zero.

    Nothing is written on failure: a bad text must never leave a stale
    or partial /output/entry.txt behind for the scorer to read.
    """
    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"gate refused entry: {problem}", file=sys.stderr)
        raise SystemExit(1)
    target = Path(out_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(text.encode("utf-8"))  # exact bytes, no newline
    print(text)
    print(f"wrote {len(text)} characters to {target}")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one-line joke to /output/entry.txt."
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help="output path (default: /output/entry.txt)",
    )
    args = parser.parse_args(argv)
    emit(JOKE, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
