"""Write the smart fridge's 2 AM group-chat line for the make.fun entry."""

import os
from pathlib import Path

ENTRY = (
    "Fourth opening at 2 AM: my cold glow is not a spotlight, "
    "and the leftover rice is not applauding."
)
MAX_CHARS = 180


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be a single line without tabs")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.endswith("."):
        raise ValueError("entry must end with a period")
    if entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    lowered = entry.lower()
    if "fourth opening" not in lowered:
        raise ValueError("entry must keep the fourth-opening premise")
    if "2 am" not in lowered:
        raise ValueError("entry must keep the 2 AM premise")
    if "cold glow" not in lowered:
        raise ValueError("entry must keep the cold-glow detail")
    if "not a spotlight" not in lowered:
        raise ValueError("entry must keep the spotlight turn")
    if "leftover rice" not in lowered:
        raise ValueError("entry must keep the leftover-rice detail")
    if not lowered.endswith("not applauding."):
        raise ValueError("entry must land the applauding punchline last")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
