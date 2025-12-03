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
    for linel in lines:
        for line in linel.split(','):
            if not '-' in line:
                continue
            start, end = line.split('-')
            start, end = int(start), int(end)
            for num in range(start, end + 1):
                if len(str(num)) % 2 != 0:
                    continue 
                if str(num)[0:len(str(num))//2] == str(num)[len(str(num))//2:]:
                    total += num
    return total

def part2(lines):
    total = 0
    for linel in lines:
        for line in linel.split(','):
            if not '-' in line:
                continue
            start, end = line.split('-')
            start, end = int(start), int(end)
            for num in range(start, end + 1):
                for i in range(1, len(str(num))//2+1):
                    if len(str(num)) % i != 0:
                        continue 
                    if str(num)[:i] * (len(str(num)) // i) == str(num):
                        total += num
                        break

    return total

if __name__ == "__main__":
    if not INPUT_FILE.exists():
        print(f"Error: {INPUT_FILE} not found")
        sys.exit(1)

    with open(INPUT_FILE) as f:
        lines = [line.strip() for line in f if line.strip()]

    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
