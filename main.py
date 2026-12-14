import os

LINE = "Sorry I'm late — my shower hit the one song where I only know the chorus, and walking out mid-chorus felt like a crime."


def main() -> None:
    """Write the one-line excuse to entry.txt and echo it to stdout."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
