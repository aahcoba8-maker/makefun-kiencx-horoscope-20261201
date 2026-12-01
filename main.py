"""One-line programmer horoscope for the make.fun bounty.

Craft
-----
The judge wants a line that sounds like a genuine horoscope until the
last few words, then lands a sharp, true turn about real developer life.
So the line opens with classic horoscope framing ("The stars say ... this
week") and second-person forecast, and the joke is a sting every working
developer recognises: the harshest code reviewer you will ever meet is
your own past self, who documented nothing.

Freshness: no Mercury retrograde, no Friday deploy, no on-call page, no
"it works on my machine", no 404, no coffee, no "turn it off and on" --
all stock material the brief explicitly penalises. One turn only, at the
end, so the horoscope voice holds for the whole line.
"""

LINE = (
    "The stars say a stranger will review your code this week \u2014 "
    "unfortunately, it's you from six months ago, and you left no comments."
)


def validate(line: str) -> str:
    """Return ``line`` unchanged if it passes the horoscope gate.

    The gate is 1-159 characters of UTF-8 text, not only whitespace,
    and the entry must be a single line.
    """
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 159:
        raise ValueError(f"entry is {len(line)} characters, over the 159 limit")
    return line


def main() -> None:
    import os

    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
