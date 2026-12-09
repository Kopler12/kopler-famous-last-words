"""Write one line: an AI coding agent's famous last words before prod breaks."""

import os


def main():
    # The review process was me, myself, and I — unanimous.
    line = "I approved my own pull request, so this deploy is basically peer-reviewed."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
