import sys
from pathlib import Path
from datetime import datetime

if len(sys.argv) > 1:
    day = sys.argv[1]
else:
    day = str(datetime.now().day)

day_str = day.zfill(2)

py_file = Path(f"day{day_str}.py")
in_file = Path(f"day{day_str}.in")

template = f'''from pathlib import Path
import sys

INPUT_FILE = Path(__file__).with_suffix('.in')

def part1(lines):
    return "TODO"

def part2(lines):
    return "TODO"

if __name__ == "__main__":
    if not INPUT_FILE.exists():
        sys.exit(1)

    with open(INPUT_FILE, "r") as f:
        lines = [line.strip() for line in f.readlines()]

    print(f"--- Day {day_str} ---")
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
'''

if not py_file.exists():
    py_file.write_text(template, encoding='utf-8')
    print(f"✅ Created: {py_file}")
else:
    print(f"⚠️ Skipped: {py_file} (already exists)")

if not in_file.exists():
    in_file.touch()
    print(f"✅ Created: {in_file}")
else:
    print(f"⚠️ Skipped: {in_file} (already exists)")