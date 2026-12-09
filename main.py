"""Inspired-by perfume: 3/4/3ml notes, 90ml alcohol, 4-week maceration (1-280)."""
import os

ENTRY = "Inspired-by, not the commercial formula: blend 3ml bergamot/mandarin/orange blossom, 4ml Turkish rose/jasmine/ylang-ylang/mimosa, 3ml patchouli/vetiver/tonka/opoponax/vanilla/white musk; add 90ml perfumer alcohol, macerate 4 weeks dark, shake daily. Patch-test; oils 10%."
LIMIT = 280
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)


def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
