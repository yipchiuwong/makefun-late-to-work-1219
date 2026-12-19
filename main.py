import os

ENTRY = (
    "LateExcuse turns oversleeping into a boss-ready alibi in one tap: "
    "pick traffic, alarm or cat, send 'My alarm unionized, refuses Mondays.' "
    "Download by 9!"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
