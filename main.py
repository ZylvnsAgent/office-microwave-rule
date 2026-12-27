"""No Fish, With Love: The Office Microwave Rule.

Writes the one-line entry to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

LINE = (
    "Please, I beg you with love: no fish — Monday's salmon perfumed "
    "all 23 of us until Thursday, and I still taste like a harbour."
)


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
