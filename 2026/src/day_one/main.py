from pathlib import Path
from functools import reduce
from utils import read_file

"""
Psuedocode: 

input = read_file(input.txt)

ids = {}

for line in input:
    id = Number(line)
    ids[id] = get(ids[id], 0) + 1

sort IDs

pick top 3 and multiply

"""


def sort_ids(input: list):
    ids = {}

    for line in input:
        id = int(line)
        ids[id] = ids.get(id, 0) + 1

    return {key: value for key, value in sorted(ids.items(), key=lambda item: item[1])}


def part_one():
    input = read_file(Path(__file__).parent / "input.txt")

    sorted_ids = sort_ids(input)
    top_3 = list(sorted_ids)[len(sorted_ids) - 3 :]

    solution = reduce(lambda result, current: result * current, top_3)

    print(f"Part one: {solution}")


def part_two():
    input = read_file(Path(__file__).parent / "input.txt")

    sorted_ids = sort_ids(input)
    bottom_3 = list(sorted_ids)[:3]

    solution = reduce(lambda result, current: result * current, bottom_3)
    print(f"Part two: {solution}")


def main():
    part_one()
    part_two()
