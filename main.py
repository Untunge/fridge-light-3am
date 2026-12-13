"""Write this entry's text to /output/entry.txt (MAKEFUN_OUTPUT_DIR
stands in for /output when running locally)."""
import os

TEXT = "3 a.m.: he's eating his sister's labelled tiramisu 'so it won't go to waste,' will blame the dog at breakfast — the dog is asleep, and lactose-intolerant."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
