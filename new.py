import sys
from pathlib import Path
from datetime import datetime

if len(sys.argv) > 1:
    day = sys.argv[1]
else:
    day = str(datetime.now().day)

day_str = day.zfill(2)
stem = f"day{day_str}"

py_file = Path(f"{stem}.py")
in_file = Path(f"{stem}.in")
test_file = Path(f"{stem}_test.in")

template = f'''import sys
from pathlib import Path

FILE_STEM = Path(__file__).stem

if len(sys.argv) > 1 and 'test' in sys.argv:
    INPUT_FILE = Path(__file__).with_name(f"{{FILE_STEM}}_test.in")
    print(f"--- TEST MODE: {{INPUT_FILE.name}} ---")
else:
    INPUT_FILE = Path(__file__).with_name(f"{{FILE_STEM}}.in")
    print(f"--- REAL MODE: {{INPUT_FILE.name}} ---")

def part1(lines):
    return 0

def part2(lines):
    return 0

if __name__ == "__main__":
    if not INPUT_FILE.exists():
        print(f"Error: {{INPUT_FILE}} not found")
        sys.exit(1)

    with open(INPUT_FILE) as f:
        lines = [line.strip() for line in f if line.strip()]

    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
'''

def create_file(path, content=None):
    if not path.exists():
        if content:
            path.write_text(content, encoding='utf-8')
        else:
            path.touch()
        print(f"Created: {path}")
    else:
        print(f"Skipped: {path} (exists)")

create_file(py_file, template)
create_file(in_file)
create_file(test_file)