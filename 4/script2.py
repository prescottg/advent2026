import sys
from script import min_instructions

if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename) as f:
        barcode = "".join(f.read().split())
    print(f"Barcode length: {len(barcode)}")
    print(min_instructions(barcode))
