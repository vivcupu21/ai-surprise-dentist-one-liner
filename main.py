"""Write one original one-liner about daily life with an AI assistant."""

import os

LINE = (
    "I told my AI assistant 'surprise me,' so it booked me a dentist "
    "appointment. Technically correct. Emotionally devastating."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
