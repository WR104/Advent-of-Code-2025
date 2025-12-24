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
    paper_rolls = set()
    for r, line in enumerate(lines):
        for c, char in enumerate(line):
            if char == '@':
                paper_rolls.add((r, c))

    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    accessible_count = 0
    for r, c in paper_rolls:
        neighbor_count = 0
        for dr, dc in directions:
            if (r + dr, c + dc) in paper_rolls:
                neighbor_count += 1
        
        if neighbor_count < 4:
            accessible_count += 1

    return accessible_count

def part2(lines):
    paper_rolls = set()
    for r, line in enumerate(lines):
        for c, char in enumerate(line):
            if char == '@':
                paper_rolls.add((r, c))

    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    total_removed = 0

    while True:
        to_remove = set()
        
        # Check every remaining roll
        for r, c in paper_rolls:
            neighbor_count = 0
            for dr, dc in directions:
                if (r + dr, c + dc) in paper_rolls:
                    neighbor_count += 1
            
            if neighbor_count < 4:
                to_remove.add((r, c))
        
        # If nothing to remove, the chain reaction stops
        if not to_remove:
            break
            
        # Update state: remove from grid and add to score
        paper_rolls -= to_remove
        total_removed += len(to_remove)

    return total_removed

if __name__ == "__main__":
    if not INPUT_FILE.exists():
        print(f"Error: {INPUT_FILE} not found")
        sys.exit(1)

    with open(INPUT_FILE) as f:
        lines = [line.strip() for line in f if line.strip()]

    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
