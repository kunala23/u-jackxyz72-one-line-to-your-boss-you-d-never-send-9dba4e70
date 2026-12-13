import os

LINE = (
    "You renamed my file final_v7_REAL, pitched my idea as yours at the "
    "all-hands, then pinged me at 2am for 'one quick fix' — if I'm invisible, "
    "stop cc'ing me."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 200
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
