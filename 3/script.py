import sys

def count_squares(grid):
    rows, cols = len(grid), len(grid[0])
    count = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != '#':
                continue
            # (r, c) is the top-left corner, try every side length that fits
            for size in range(1, min(rows - r, cols - c)):
                if (grid[r][c + size] == '#'
                        and grid[r + size][c] == '#'
                        and grid[r + size][c + size] == '#'):
                    count += 1

    return count

if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename) as f:
        grid = [line.strip() for line in f if line.strip()]
    print(count_squares(grid))
