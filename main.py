"""Late Again — writes one App Store description to /output/entry.txt."""

import os

DESCRIPTION = """Late Again — One-Tap Excuses for Work
Late for work? Tap the culprit — train, toddler, alarm, cat — pick sheepish or shameless, and send your boss one believable excuse in ten seconds.
• Believability meter warns you before you send
• Remembers every excuse, so you never repeat one
• Backup reply ready for the dreaded "again?"
Today's favorite: "My toddler hid one shoe, then wore the other to breakfast."
Download Late Again and walk in smiling."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(DESCRIPTION)


if __name__ == "__main__":
    main()
