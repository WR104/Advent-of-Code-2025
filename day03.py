import sys
from pathlib import Path

FILE_STEM = Path(__file__).stem

if len(sys.argv) > 1 and 'test' in sys.argv:
    INPUT_FILE = Path(__file__).with_name(f"{FILE_STEM}_test.in")
    print(f"--- TEST MODE: {INPUT_FILE.name} ---")
else:
    INPUT_FILE = Path(__file__).with_name(f"{FILE_STEM}.in")
    print(f"--- REAL MODE: {INPUT_FILE.name} ---")

def part1(lines):
    total = 0
    for line in lines:
        cur = 0
        first, second = 0, 0
        for i, c in enumerate(line[:-1]):
            c = int(c)
            if c > first:
                first = c
                for j in line[i+1:]:
                    j = int(j)
                    if j > second:
                        second = j
                        if cur < first * 10 + second:
                            cur = first * 10 + second
                second = 0
        total += cur
    return total

def part2(lines):
    res = 0
    N = 12
    for line in lines:
        idx = 0
        digits = []
        for remaining in range(N, 0, -1):
            end = len(line) - (remaining - 1)
            window = line[idx:end]
            best = max(window)
            digits.append(best)
            idx += window.find(best) + 1
        res += int("".join(digits))
    return res

if __name__ == "__main__":
    if not INPUT_FILE.exists():
        print(f"Error: {INPUT_FILE} not found")
        sys.exit(1)

    with open(INPUT_FILE) as f:
        lines = [line.strip() for line in f if line.strip()]

    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
