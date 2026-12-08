import os


def build_entry():
    parts = (
        "Ask for help before you need it",
        "'I'm starting over, can you show me how?'",
        "pride is the heaviest luggage.",
    )
    return " \u2014 ".join([parts[0], parts[1]]) + " \u2014 " + parts[2]


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    line = build_entry()
    assert 1 <= len(line) <= 120, "entry must be 1-120 chars"
    assert line.count("\n") == 0, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(line)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
