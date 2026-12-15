import os
from pathlib import Path


def main():
    # The fridge speaks for itself; we just deliver the text exactly.
    here = Path(__file__).resolve().parent
    text = (here / "line.txt").read_text(encoding="utf-8").strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir)
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
