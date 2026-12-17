# Advent of code Day 2 | 2026
# https://adventofcode.com/2026/day/2
print("Advent of code Day 2 | 2026\n")

import time
start_time = time.time()

with open("./input/2_day.in", "r") as f:
    data = f.readline().strip()


# Solution
result_1, result_2 = None, None
PATTERN = "roygbv"

def robot(program, pattern) -> int:
    current = 0
    result = 0

    for color in program:
        total = 0

        while pattern[current] != color or total == 0:
            current += 1
            total += 1

            if current >= len(pattern):
                current %= len(pattern)

        result += total

    return result


sorted_data = ""
pattern_set = [chr for chr in PATTERN if data.count(chr)]
current = "r" if "r" in pattern_set else pattern_set[-1]

while pattern_set:
    item = pattern_set.pop(pattern_set.index(current)) 
    sorted_data += item * data.count(item)
    
    current_index = PATTERN.index(current)
    max_dist = -1
    for i, nxt in enumerate(PATTERN):
        if nxt not in pattern_set:
            continue

        dist = (i - current_index) % len(PATTERN)

        if dist > max_dist:
            max_dist = dist
            current = nxt


result_1 = robot(data, PATTERN)
result_2 = robot(sorted_data, PATTERN)


# Result
print(f"[PART 1]  {result_1}")
print(f"[PART 2]  {result_2}")

print(f"\nTotal Time: {((time.time() - start_time) * 10):.2f} ds")