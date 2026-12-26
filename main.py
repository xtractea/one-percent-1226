"""Last words from a phone at one percent."""

BATTERY = 1
WORDS = (
    "Tell my charger I loved her, delete my screenshots, and if I wake up "
    "at 100% pretend this dramatic goodbye never happened."
)


MAX_CHARS = 160  # exclusive: the brief asks for under 160 characters


def final_transmission(level, words):
    assert level == 1, level
    assert 0 < len(words) < MAX_CHARS, len(words)
    assert "\n" not in words and words.endswith(".")
    for keyword in ("charger", "screenshots", "100%"):
        assert keyword in words, keyword
    return words


if __name__ == "__main__":
    print(final_transmission(BATTERY, WORDS))
