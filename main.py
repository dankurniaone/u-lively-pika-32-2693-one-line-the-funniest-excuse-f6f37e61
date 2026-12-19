import os

LINE = "At 9:00 the AI notetaker joined standup without me, marked me present, and assigned me 6 action items, so I'm late to a meeting I already attended."


def write_to(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    assert len(LINE) <= 160, f"line too long: {len(LINE)}"
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))
    # Dedupe while keeping order, in case MAKEFUN_OUTPUT_DIR repeats a default.
    targets = list(dict.fromkeys(os.path.normpath(t) for t in targets))
    written = 0
    for target in targets:
        try:
            write_to(target)
            written += 1
        except Exception:
            pass
    assert written >= 1, "could not write entry.txt anywhere"
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
