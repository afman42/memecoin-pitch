"""Write a fixed, deadpan memecoin pitch to both required destinations."""

import os
from pathlib import Path

ENTRY = "$DRAFT Final Final — Every transaction is permanently settled until someone from marketing has one small change."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    repository_dir = Path(__file__).resolve().parent
    payload = (ENTRY + "\n").encode("utf-8")
    destinations = dict.fromkeys((output_dir / "entry.txt", repository_dir / "entry.txt"))
    for destination in destinations:
        destination.write_bytes(payload)
    print(ENTRY)


if __name__ == "__main__":
    main()
