"""Write one short, sendable excuse for being late to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I put my keys somewhere safe last night, "
    "and past me is refusing to testify."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
