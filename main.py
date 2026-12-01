# Entry program for a make.fun one-line contest.
LINE = "This isn't the free stuff outside — it's small-batch, hand-chipped vintage ice, aged 10,000 years. One cube in your beak and your waddle looks expensive."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
