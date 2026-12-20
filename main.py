"""One Packet, One Genius Upgrade: write the entry sentence to entry.txt."""

import os
from pathlib import Path

SENTENCE = (
    "Drizzle 10ml mayu (3 garlic cloves fried in oil 4 minutes at 160C "
    "until mahogany-black and smoky-sweet) over steaming, glossy strands "
    "for true ramen-counter depth in every slurp."
)


OUTPUT_NAME = "entry.txt"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_NAME).write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
