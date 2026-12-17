# SPDX-License-Identifier: MIT
"""Write one short excuse text for a boss after waking up two hours late."""

import os

ENTRY = (
    "Boss, sorry, just woke up fully dressed, laptop open, zero memory of "
    "either. Sleep-me prepared, then resigned. Two hours late; racing in, "
    "staying late."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
