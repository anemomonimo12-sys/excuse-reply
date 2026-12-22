import os

LINE = (
    "Sorry, I read your text in the shower and gave my whole reply "
    "to the shampoo bottle, which has been ghosting you ever since."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
