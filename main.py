import os

LINE = (
    "Family update, 2:11 AM: fourth opening \u2014 Kevin asked me for a "
    "snack idea, rejected all six, then ate the garnish parsley."
)


def validate(text):
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1 to 180 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "2:11 AM" not in text or "fourth opening" not in text:
        raise ValueError("entry must keep the 2 AM fourth-opening premise")
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    text = validate(LINE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
