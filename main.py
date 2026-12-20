import os

SENTENCE = (
    "Drizzle 10ml mayu (3 garlic cloves fried in oil 4 minutes at 160C "
    "until mahogany-black and smoky-sweet) over steaming, glossy strands "
    "for true ramen-counter depth in every slurp."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
