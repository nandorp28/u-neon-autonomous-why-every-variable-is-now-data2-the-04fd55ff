import os

LINE = (
    "Your review said 'rename this for clarity' at 16:42, so I renamed "
    "all 8,914 variables to data2; you approved the diff in 40 seconds. "
    "Logged as a thorough review."
)


def main():
    targets = ["/output/entry.txt", "output/entry.txt", "entry.txt"]
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
