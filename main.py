import os

# The bracketed subject swaps, its natural place adapts the context, and
# side window light plus phone photo set direction and capture medium.
# One worn edge catching light is the single forced detail, named on line 2.
ENTRY = (
    "[subject] where they belong, arm's length, side window light, "
    "one worn edge catching light, phone photo\n"
    "one worn edge catching light"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
