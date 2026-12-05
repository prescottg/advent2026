import sys

def count_rotated_squares(grid):
    trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == '#'}
    tree_list = sorted(trees)
    count = 0

    for r1, c1 in tree_list:
        for r2, c2 in tree_list:
            if (r1, c1) == (r2, c2):
                continue
            # turn the edge p1 -> p2 by 90 degrees to get the other two corners
            dr, dc = r2 - r1, c2 - c1
            if (r2 - dc, c2 + dr) in trees and (r1 - dc, c1 + dr) in trees:
                count += 1

    # every square gets found once from each of its 4 edges (going one way round)
    return count // 4

if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename) as f:
        grid = [line.strip() for line in f if line.strip()]
    print(count_rotated_squares(grid))
