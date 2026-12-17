import os

LINE = (
    "I wrote 'works on my machine' because the full instructions were "
    "'be me, on this laptop, in the fugue state' and that felt too "
    "honest for a README."
)


def main():
    # One line, one breath: the confession is the whole program.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
