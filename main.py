"""Name Santa's backup reindeer in a single line.

The joke is layered into the name itself: Stan Byme reads aloud as
"stand by me", which is exactly his job -- he stands by the sleigh,
year after year, waiting for the one phone call that promotes him.
"""

import os


def checked_line(text):
    """Return text only if it fits the one-line, 160-character gate."""
    assert isinstance(text, str), "the entry must be text"
    assert "\n" not in text and "\r" not in text, "the entry must be one line"
    assert 1 <= len(text) <= 160, "the entry must be 1-160 characters"
    assert text.strip(), "the entry must not be only whitespace"
    assert text == text.strip(), "no padding: every byte should be joke"
    return text


def backup_reindeer_line():
    # Revised for economy: the colon replaces a whole relative clause,
    # and "parked" literalises the standby pun -- he is not merely
    # waiting, he is stationed there, engine off, since 1985.
    return checked_line(
        "Stan Byme, Santa's backup reindeer: parked by the sleigh "
        "since 1985, waiting for Rudolph to call in sick."
    )


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(backup_reindeer_line() + "\n")


if __name__ == "__main__":
    main()
