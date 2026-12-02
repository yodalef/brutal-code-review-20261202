# Entry for "The Brutal Code Review One-Liner" — a make.fun one-liner.
import os

TEXT = "This try block catches every exception and logs 'success' — the code doesn't handle errors, it just lies about them in a calmer voice."
LIMIT = 240


def entry() -> str:
    text = TEXT.strip()
    assert text, "review comment must not be empty"
    assert len(text) <= LIMIT, "review comment is over the 240 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
