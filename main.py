"""Last words from a phone at one percent."""

BATTERY = 1
WORDS = (
    "Tell my charger I loved her, delete my screenshots, and if I wake up "
    "at 100% pretend this dramatic goodbye never happened."
)


def final_transmission(level, words):
    assert level == 1
    assert len(words) < 160, len(words)
    assert "charger" in words
    return words


print(final_transmission(BATTERY, WORDS))
