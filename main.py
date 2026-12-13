import os

ENTRY = (
    "Bitcoin closes Friday, Dec 18 at $51,240: $10B+ of Q4 long liquidations "
    "and Fear & Greed at 7 leave shorts crowded into thin year-end books."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
