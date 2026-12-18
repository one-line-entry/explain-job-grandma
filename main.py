from pathlib import Path

ENTRY = (
    "Grandma, I'm a cloud engineer: I keep other people's photo albums "
    "in a very organized sky and fix the ladder when it rains."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
