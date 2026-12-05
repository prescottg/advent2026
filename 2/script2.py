import sys
from collections import Counter

COLORS = "roygbv"

def greedy_distance(program):
    remaining = Counter(program)
    position = 0  # starting at red
    total = 0
    order = []

    for _ in range(len(program)):
        # try the furthest move first: distance 6 is the same color, 5 is one behind, ...
        for steps in range(len(COLORS), 0, -1):
            target = (position + steps) % len(COLORS)
            if remaining[COLORS[target]]:
                break
        remaining[COLORS[target]] -= 1
        order.append(COLORS[target])
        total += steps
        position = target

    return total, "".join(order)

if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename) as f:
        program = "".join(f.read().split())
    total, order = greedy_distance(program)
    print(total)
