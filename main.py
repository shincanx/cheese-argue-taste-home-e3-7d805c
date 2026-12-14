import os

ENTRY = (
    "Grilled cheese: mayo outside instead of butter, sharp cheddar inside, "
    "pressed till sizzling, golden and lacy-crisp; cut diagonally, pull "
    "slow, let the molten cheese argue."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
