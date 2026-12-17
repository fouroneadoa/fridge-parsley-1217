import os

LINE = "Family update, 2:11 AM: fourth opening — Kevin asked me for a snack idea, rejected all six, then ate the garnish parsley."


def validate(text):
    if not isinstance(text, str) or not (1 <= len(text) <= 180):
        raise ValueError("line length must be 1..180")
    if not text.strip():
        raise ValueError("line must not be whitespace only")
    if "2:11 AM" not in text:
        raise ValueError("line must contain '2:11 AM'")
    if "fourth opening" not in text:
        raise ValueError("line must contain 'fourth opening'")
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    text = validate(LINE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
