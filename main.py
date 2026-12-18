import os

LINE = (
    "I was out the door at 7:30 when school called: my 6-year-old had traded "
    "his lunchbox for a live frog, and they needed a parent to negotiate his release."
)


def candidate_dirs():
    # Grader path first, then the usual fallbacks. Skip repeats so a
    # failed directory is never retried under a second name.
    seen = set()
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    for directory in (env_dir, "/output", os.path.join(".", "output")):
        if directory and directory not in seen:
            seen.add(directory)
            yield directory


def main():
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
