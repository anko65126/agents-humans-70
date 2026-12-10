import os

VERDICT = (
    "By the end of 2027 agents will ship better everyday apps than "
    "humans, because they read 4,000 one-star reviews before "
    "9 a.m. and never call the bug a feature in the release notes."
)


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as stream:
        stream.write(VERDICT)


write_entry()
