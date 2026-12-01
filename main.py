"""Housecat's one-line apology: coffee, keyboard, zero regret."""
import os

LINE = "Sorry, I knocked your coffee onto the keyboard, but the cup was blocking my 3 p.m. sunbeam, and sunbeams outrank your passwords."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
