import os

LINE = 'MIDNIGHT HONEY-CHILI CRUNCH TOAST\n1 slice of bread, toasted dark and crisp.\nSpread thick with peanut butter while it is hot, so it goes glossy. Lay banana coins over it in one layer. Drizzle with honey, then finish with a brave pinch of chili flakes.\nEat it standing at the counter, lights off, in total silence: sweet, salty and warm, with a slow little burn at the end - the taste of a decision you would absolutely make again.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
