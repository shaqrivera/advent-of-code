from pathlib import Path
from typing import List, Tuple
from utils import read_file

PAPER_ROLL = '@'
BLANK_SPACE = '.'
MAXIMUM_ADJACENT = 4

def handle_comparison(comparison: str):
    if comparison == PAPER_ROLL:
        return 1
    else:
        return 0


def check_position(x: int, y: int, input: List[str]):
    adjacent_count = 0
    row = input[y]
    # Look left
    if x > 0:
        comparison = row[x - 1]
        adjacent_count += handle_comparison(comparison)
        # Look up + left
        if y > 0:
            comparison = input[y - 1][x - 1]
            adjacent_count += handle_comparison(comparison)
        # Look down + left
        if y < (len(input) - 1):
            comparison = input[y + 1][x - 1]
            adjacent_count += handle_comparison(comparison)
    # Look right
    if x < (len(row) - 1):
        comparison = row[x + 1]
        adjacent_count += handle_comparison(comparison)
        # Look up + right
        if y > 0:
            comparison = input[y - 1][x + 1]
            adjacent_count += handle_comparison(comparison)
        # Look down + right
        if y < (len(input) - 1):
            comparison = input[y + 1][x + 1]
            adjacent_count += handle_comparison(comparison)
    # Look above
    if y > 0:
        comparison = input[y - 1][x]
        adjacent_count += handle_comparison(comparison)
    # Look below
    if y < (len(input) - 1):
        comparison = input[y + 1][x]
        adjacent_count += handle_comparison(comparison)
    if adjacent_count < MAXIMUM_ADJACENT:
        return True
    else:
        return False

def part_one(input: List[str]):
    result = 0
    y = 0
    for line in input:
        x = 0
        for char in line:
            if char == PAPER_ROLL:
                accessible = check_position(x, y, input)
                if accessible:
                    result += 1
            x += 1
        y += 1
    print(f"Part one: The answer if {result}")

def transform_input(input: List[str], removed_coordinates: List[Tuple[int, int]]):
    transformed = input.copy()
    for x, y in removed_coordinates:
        row = transformed[y]
        transformed[y] = row[:x] + BLANK_SPACE + row[x+1:]
    return transformed


def part_two(input: List[str]):
    result = 0
    first_run = True
    while first_run or len(removed_coordinates):
        removed_coordinates = []
        y = 0
        first_run = False
        for line in input:
            x = 0
            for char in line:
                if char == PAPER_ROLL:
                    accessible = check_position(x, y, input)
                    if accessible:
                        result += 1
                        removed_coordinates.append((x, y))
                x += 1
            y += 1
        input = transform_input(input, removed_coordinates)
    print(f"Part two: The answer if {result}")

def main():
    input = []
    for line in read_file(Path(__file__).parent / "input.txt"):
        input.append(line)
    part_one(input)
    part_two(input)