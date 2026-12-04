"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence and under
200 characters, to /output/entry.txt. Pure stdlib, deterministic, no
network at runtime.
"""

import os

JOKE = (
    "Our office plant died, so HR held a wellness seminar for the "
    "surviving plants, and now the ficus has a therapist and I have "
    "a performance review."
)


def main() -> None:
    # Gate self-check: exactly one sentence, 1-199 characters.
    assert 1 <= len(JOKE) <= 199, f"joke is {len(JOKE)} chars"
    assert JOKE.count(".") == 1 and JOKE.endswith("."), "not one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
