"""One-line entry for make.fun: 2 A.M. bank text."""
import os

LINE = "It's your account: at 2:07 A.M. you spent $249 on a sword 'for home defense,' leaving $63 — burglars fear you now, but so does your rent."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
