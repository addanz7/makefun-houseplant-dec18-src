import os

ENTRY = "Day seven without water: I've started telling the other plants you're dead, so if you come back, please act natural."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY  # a true one-liner
for _token in ("Day seven without water", "other plants", "you're dead", "act natural"):
    assert _token in ENTRY, _token  # week unwatered, plant voice, menace, punchline


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
