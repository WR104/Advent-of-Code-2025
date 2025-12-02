from pathlib import Path
import sys

INPUT_FILE = Path(__file__).with_suffix('.in')

def part1(lines):
    dial = 50
    count = 0
    moves = {'R': 1, 'L': -1} 
    
    for line in lines:
        dial = (dial + moves[line[0]] * int(line[1:])) % 100
        count += (dial == 0)
        
    return count

def part2(lines):
    dail = 50
    count = 0
    for line in lines:
        opt = 1 if line[0] == 'R' else -1
        val = int(line[1:])
        count += val // 100
        for _ in range(val % 100):
            dail = (dail + opt) % 100
            if dail == 0:
                count += 1
    return count

if __name__ == "__main__":
    if not INPUT_FILE.exists():
        sys.exit(1)

    with open(INPUT_FILE, "r") as f:
        lines = [line.strip() for line in f.readlines()]

    print(f"--- Day 01 ---")
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
