import os

ENTRY = "My grandfather's miso soup the morning after my grandmother's funeral — he had never cooked in sixty years of marriage, it was mostly hot water, and I drank three bowls and cried into the last one."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
