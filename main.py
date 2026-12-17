"""Write the group-chat-ending reply to /output/entry.txt.

Revision: the snack ruling was cute but nobody has to obey it. The final
line is a mock-official motion with a real cost for replying — hosting
family dinner and explaining the thread to Grandma — so silence wins.
16 words, inside the 25-word brief and the 280-character gate.
"""

import os

ENTRY = (
    "Motion passed: whoever replies next hosts family dinner and "
    "explains this entire thread to Grandma.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
