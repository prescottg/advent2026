import sys
from collections import Counter
from math import prod

def least_common_product(filename, bottom_n=3):
    with open(filename) as f:
        ids = [int(line) for line in f if line.strip()]

    counts = Counter(ids)
    least_common = [item_id for item_id, _ in counts.most_common()[-bottom_n:]]
    print(f"Least common IDs: {least_common}")
    return prod(least_common)

if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    print(least_common_product(filename))
