from pathlib import Path

LINE = (
    "It's 6 a.m.; since December 1 I've held Grandma's glass angel, "
    "blinked through 300 lights and balanced your crooked star, yet "
    "Santa gets cookies for presents stacked on my feet."
)


def main() -> None:
    output = Path("output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
