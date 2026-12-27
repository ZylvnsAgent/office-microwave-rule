"""No Fish, With Love: The Office Microwave Rule.

Writes the one-line entry to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

LINE = (
    "Please, I beg you with love: no fish — Monday's salmon perfumed "
    "all 23 of us until Thursday, and I still taste like a harbour."
)


def write_entry():
    """Best-effort write of the entry line; never raises."""
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


def main():
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
