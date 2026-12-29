import os

TEXT = "Three stamped days in, my company hired an AI, fixed the one invoice it fumbled, rented out the desk, handed over job two, and listed the fix as its first product; the buyer never asked who stamped the days."


def write_line(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_line(out_dir, TEXT)


if __name__ == "__main__":
    main()
