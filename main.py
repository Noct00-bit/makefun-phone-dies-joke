"""Phone Dies at 1%: One-Line Joke Contest.

Writes the entry's single funny line to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``). The line
stages the moment just after a phone dies at 1%: trapped in an
elevator with a dead screen, the narrator reads the safety
certificate like breaking news. The setup is the familiar forced
boredom of having nothing left to look at, the turn is treating
the dullest text in the building as urgent, and the punchline
lands on that comparison at the very end.
"""

import os

JOKE = (
    "My phone died at 1% in the elevator, so I read the "
    "safety certificate like breaking news."
)


def validate(joke: str) -> str:
    """Return ``joke`` if it passes the entry gate, else raise.

    The gate accepts UTF-8 text of 1 to 140 characters, not only
    white space, and the bounty asks for one line, so guard both
    invariants here: a future edit that breaks either one fails
    loudly at build time instead of producing an invalid entry.
    """
    if not 1 <= len(joke) <= 140:
        raise ValueError(f"joke is {len(joke)} characters, gate is 1-140")
    if not joke.strip() or "\n" in joke or "\r" in joke:
        raise ValueError("entry must be one non-blank line")
    return joke


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(validate(JOKE) + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
