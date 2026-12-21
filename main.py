import os

LINE = (
    "Your glass was sitting on the edge like it wanted a story, "
    "so I gave it a plot twist and gravity handled the publishing. You're welcome."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
