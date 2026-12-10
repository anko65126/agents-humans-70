import os

TEXT = "By the end of 2027 agents will ship better everyday apps than humans, because they read 4,000 one-star reviews before 9 a.m. and never call the bug a feature in the release notes."


def main():
    # Keep the verdict byte-for-byte stable for the grader.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
