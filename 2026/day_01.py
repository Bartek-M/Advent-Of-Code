# Advent of code Day 1 | 2026
# https://adventofcode.com/2026/day/1
print("Advent of code Day 1 | 2026\n")
import time

with open("./input/day_1.in", "r") as f:
    data = [int(line.strip()) for line in f.readlines()]


# Part 1
start_1 = time.time()

values = set(data)
most_common = {}

for value in values:
    value_count = data.count(value)
    min_count = min(most_common.values()) if most_common != {} else None

    if not min_count or min_count < value_count or len(most_common.values()) < 3:
        most_common[value] = value_count # value: count - unique dict id's

    if len(most_common.values()) > 3:
        min_value = [key for key, val in most_common.items() if val == min_count][0]
        del most_common[min_value]

result_1 = (lambda x,y,z: x * y * z)(*most_common.keys())
print(f"[PART 1]  Time: {((time.time() - start_1) * 10):.2f} ds  Result: {result_1}")


# Part 2
start_2 = time.time()

values = set(data)
most_common = {}

for value in values:
    value_count = data.count(value)
    max_count = max(most_common.values()) if most_common != {} else None

    if not max_count or max_count > value_count or len(most_common.values()) < 3:
        most_common[value] = value_count # value: count - unique dict id's

    if len(most_common.values()) > 3:
        max_value = [key for key, val in most_common.items() if val == max_count][0]
        del most_common[max_value]

result_2 = result_1 = (lambda x,y,z: x * y * z)(*most_common.keys())
print(f"[PART 2]  Time: {((time.time() - start_2) * 10):.2f} ds  Result: {result_2}")
