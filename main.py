"""One Word for Monday: Aurora.

Aurora is my one-word replacement name for Monday. It is the Roman
goddess of the dawn, so it reads as a proper name, not a description or
a joke: the first light of a new day, which is exactly what the first
day of the working week feels like. It is short, easy to say out loud,
easy to remember after hearing it once, and it slides into ordinary
sentences wherever Monday would go: "See you Aurora", "by Aurora",
"on Aurora morning".

The program writes the word, and nothing else, to /output/entry.txt
with no trailing newline, and prints it to stdout.
"""

import os

WORD = "Aurora"


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
