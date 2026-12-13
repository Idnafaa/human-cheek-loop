"""A two-star review of being human, written to entry.txt.

The complaint: a cheek bitten once swells into the bite zone, so
every following meal re-bites it. The review says so in one
sentence and closes on its star rating.
"""

import os
from pathlib import Path

# Defect, loop, subscription punchline with the verdict attached.
PARTS = (
    "Design flaw: bite your cheek once, ",
    "it swells into the bite zone, and every meal ",
    "renews the injury like a subscription: ★★☆☆☆",
)


def review() -> str:
    """The single sentence the judge reads."""
    return "".join(PARTS)


def output_folder(environ=None) -> Path:
    """MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    environ = os.environ if environ is None else environ
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        if environ.get(name):
            return Path(environ[name])
    return Path("/output")


def write_entry() -> Path:
    """Create the folder when needed and store the review there."""
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(review() + "\n", encoding="utf-8")
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
