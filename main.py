"""One Line for 2027: Bitcoin and AI — writes the entry line to /output/entry.txt."""
import os

LINE = 'By Dec 2027, I expect at least one AI agent to hold its own Bitcoin wallet and pay another agent for work on-chain, in small amounts, with no human approving each payment.'


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must fit the 200-character gate"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
