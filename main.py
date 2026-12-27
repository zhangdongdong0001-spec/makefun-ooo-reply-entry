# New Year's Day out-of-office reply entry for make.fun.
import os

ENTRY = (
    "I am out of office for New Year's Day, currently in a committed "
    "relationship with my couch and last night's dumplings, and will "
    "reply next year, which is technically tomorrow."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
