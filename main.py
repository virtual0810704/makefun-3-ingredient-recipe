import os

LINE = (
    "200g spaghetti, butter, miso: brown 3 tbsp butter till nutty, "
    "whisk in 1 tbsp miso and a ladle of pasta water, toss till "
    "glossy — ramen-shop rich."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
