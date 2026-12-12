"""The wallet speaks for itself, one day after payday."""

import os


def wallet_line() -> str:
    parts = [
        "Payday-me had plans;",
        "then rent took $850,",
        "the 'small' Steam sale took $63.48,",
        "and I now contain one loyalty card and the confidence",
        "of a man who said 'drinks are on me' twice.",
    ]
    return " ".join(parts)


def main() -> None:
    destination = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    path = os.path.join(destination, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as stream:
        stream.write(wallet_line())


if __name__ == "__main__":
    main()
