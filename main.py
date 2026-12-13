"""The fridge light's 3 a.m. testimony.

Every required beat is in the one line: the concrete leftover (the
sister's last tiramisu slice), the mumbled excuse (just checking it
is good), the breakfast scapegoat (the cat), and the closing turn —
the light illuminates the crime scene, it does not provide an alibi.
"""

import os
from pathlib import Path

ENTRY = (
    "3 a.m. and that's your sister's last tiramisu slice — "
    "'just checking it's good' dies at breakfast when you blame "
    "the cat; I light the crime, not your alibi."
)

MAX_CHARS = 160


def output_dir() -> Path:
    """Where entry.txt belongs: the grader's dir, else beside this file."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}")
    # Guard the four mandatory beats so an edit cannot silently drop one:
    # leftover, excuse, breakfast blame, and the closing turn.
    for beat in ("tiramisu slice", "just checking", "blame the cat", "alibi"):
        if beat not in ENTRY:
            raise ValueError(f"entry is missing its {beat!r} beat")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
