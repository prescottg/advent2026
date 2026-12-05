import sys

COLORS = "roygbv"

def travel_distance(program):
    position = 0  # starting at red
    total = 0

    for color in program:
        target = COLORS.index(color)
        # always the *next* waypoint of that color, so same color is a full lap
        steps = (target - position - 1) % len(COLORS) + 1
        total += steps
        position = target

    return total

if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename) as f:
        program = "".join(f.read().split())
    print(travel_distance(program))
