import sys

def fits_period(barcode, period):
    # every known color in the same position mod period has to agree
    seen = {}
    for i, color in enumerate(barcode):
        if color == '?':
            continue
        if seen.setdefault(i % period, color) != color:
            return False
    return True

def min_instructions(barcode):
    for period in range(1, len(barcode) + 1):
        if fits_period(barcode, period):
            return period
    return len(barcode)

if __name__ == "__main__":
    filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(filename) as f:
        barcodes = [line.strip() for line in f if line.strip()]
    print(sum(min_instructions(b) for b in barcodes))
