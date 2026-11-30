import os

# One-line entry: the funniest excuse for skipping the gym (max 200 chars per kit).
LINE = "I was going to the gym, but my couch filed a restraining order against my running shoes and honestly, I respect the paperwork."

def main():
    text = LINE.strip()
    if not text or len(text) > 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
