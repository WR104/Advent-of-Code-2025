import sys
from pathlib import Path
from utils import split_sections

FILE_STEM = Path(__file__).stem

if len(sys.argv) > 1 and 'test' in sys.argv:
    INPUT_FILE = Path(__file__).with_name(f"{FILE_STEM}_test.in")
    print(f"--- TEST MODE: {INPUT_FILE.name} ---")
else:
    INPUT_FILE = Path(__file__).with_name(f"{FILE_STEM}.in")
    print(f"--- REAL MODE: {INPUT_FILE.name} ---")

def merge_intervals(rules):
    # 1. 解析并排序
    intervals = []
    for r in rules:
        s, e = map(int, r.split('-'))
        intervals.append((s, e))
    intervals.sort() # 默认按 tuple 第一个元素(start)排序

    # 2. 合并
    merged = []
    for start, end in intervals:
        if not merged:
            merged.append([start, end])
        else:
            last_start, last_end = merged[-1]
            if start <= last_end + 1: # +1 是为了把相邻的也连起来 (例如 3-5 和 6-10)
                # 有重叠，更新前一个区间的结尾
                merged[-1][1] = max(last_end, end)
            else:
                # 无重叠，加入新区间
                merged.append([start, end])
    return merged

    
def part1(lines):
    rules, updates = split_sections(lines)
    count = 0
    parsed_rules = []
    for r in rules:
        s, e = map(int, r.split('-'))
        parsed_rules.append((s, e))

    for u in updates:
        num = int(u)
        if any(s <= num <= e for s, e in parsed_rules):
            count += 1
    return count

def part2(lines):
    # 1. Parse the ranges from the first section of the input
    ranges = []
    for line in lines:
        # Stop reading when we hit the blank line
        if not line.strip():
            break
        start, end = map(int, line.split('-'))
        ranges.append((start, end))

    # 2. Sort ranges by their start value (Critical for merging)
    ranges.sort()

    # 3. Merge overlapping or adjacent intervals
    merged = []
    for start, end in ranges:
        if not merged:
            merged.append([start, end])
        else:
            last_start, last_end = merged[-1]
            
            # If current range overlaps or touches the previous range
            # (e.g. 3-5 and 6-10 are adjacent, so we merge them too)
            if start <= last_end + 1:
                merged[-1][1] = max(last_end, end)
            else:
                merged.append([start, end])

    # 4. Sum the lengths of the merged intervals
    total_fresh = 0
    for start, end in merged:
        total_fresh += (end - start + 1)

    return total_fresh

if __name__ == "__main__":
    if not INPUT_FILE.exists():
        print(f"Error: {INPUT_FILE} not found")
        sys.exit(1)

    with open(INPUT_FILE) as f:
        lines = f.read().splitlines()
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
