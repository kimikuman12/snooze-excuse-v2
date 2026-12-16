#!/usr/bin/env python3
"""One-line excuse for hitting snooze.

Revision: kept the courtroom image (pillow as counsel, nine minutes as
deliberation) over weaker alarm-as-villain variants, and made the output
write atomic-ish by writing the full line in one call.
"""
import os

LINE = "I hit snooze because my pillow presented compelling evidence, and the jury needed nine more minutes."


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
