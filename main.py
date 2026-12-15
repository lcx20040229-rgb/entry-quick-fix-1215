import os

ENTRY = "Quick fix update: I renamed one variable, discovered it was load-bearing, and now I'm happily rewriting the entire cathedral it held up — see you in three days! 🏗️"


def main():
    # Default output is /output/entry.txt; OUTPUT_PATH allows local verification.
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
