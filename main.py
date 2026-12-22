import os

TAG = (
    "To: Grandma, from your dentures — we're hiding in the eggnog again. "
    "The teeth in this box are decoys. Merry Christmas!"
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, len(TAG)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAG)


if __name__ == "__main__":
    main()
