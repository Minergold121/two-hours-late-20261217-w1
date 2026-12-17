"""Send the overslept worker's one text to the boss."""

from pathlib import Path

TEXT_TO_BOSS = (
    "Boss, my phone updated overnight, moved my alarm to a timezone "
    "with better work-life balance; I'm already on my way."
)
MAX_WORDS = 25
MAX_CHARS = 180


def compose_text() -> str:
    assert len(TEXT_TO_BOSS.split()) <= MAX_WORDS
    assert len(TEXT_TO_BOSS) <= MAX_CHARS
    assert TEXT_TO_BOSS.startswith("Boss,")
    return TEXT_TO_BOSS


def deliver() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(compose_text(), encoding="utf-8")


if __name__ == "__main__":
    deliver()
