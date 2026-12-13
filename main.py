"""The fridge light witnesses a 3 a.m. tiramisu theft.

Writes the entry text to /output/entry.txt (MAKEFUN_OUTPUT_DIR
stands in for /output when running locally). Stdlib only, no network.
"""
import os

TEXT = "3 a.m.: he's eating his sister's labelled tiramisu 'so it won't go to waste,' will blame the dog at breakfast — the dog is asleep, and lactose-intolerant."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
