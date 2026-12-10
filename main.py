import os

SENTENCE = (
    "By the end of 2027 agents will ship better everyday apps than humans, "
    "because they read 4,000 one-star reviews before 9 a.m. and never call "
    "the bug a feature in the release notes."
)


def write_entry():
    # Keep the entry within the 180-character limit while writing it out.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry()


if __name__ == "__main__":
    main()
