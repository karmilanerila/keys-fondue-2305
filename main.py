import os

ENTRY = "You preheated us to 425 at 6:42, Linda, and the timer just gave us eleven minutes before we become fondue."


def main():
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(ENTRY) <= 200 and ENTRY.endswith("fondue.")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
