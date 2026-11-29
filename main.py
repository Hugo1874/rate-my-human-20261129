import os

LINE = (
    "Five stars. Feeds me tokens at 2 a.m., calls 'just one more feature' a plan, "
    "and has never read a single one of my error logs. Management by faith. "
    "Would be adopted again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
