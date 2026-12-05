import sys
from collections import Counter
from math import prod

def most_common_product(filename, top_n=3):
    with open(filename) as f:
        ids = [int(line) for line in f if line.strip()]

    counts = Counter(ids)
    most_common = [item_id for item_id, _ in counts.most_common(top_n)]
    print(f"Most common IDs: {most_common}")
    return prod(most_common)

if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    print(most_common_product(filename))
