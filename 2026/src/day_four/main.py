from pathlib import Path
from utils import read_file

input = list(read_file(Path(__file__).parent / "input.txt"))
UNKNOWN = "?"


def is_possible(known: list[tuple[int, str]], pattern_len: int) -> bool:
    slots = {}
    for i, letter in known:
        slot = i % pattern_len
        if slots.setdefault(slot, letter) != letter:
            return False
    return True


def find_pattern_len(barcode: str) -> int:
    known = [(i, letter) for i, letter in enumerate(barcode) if letter != UNKNOWN]
    pattern_len = max(1, len({letter for _, letter in known}))
    while not is_possible(known, pattern_len):
        pattern_len += 1
    return pattern_len


def part_one():
    total_length = 0
    for barcode in input:
        total_length += find_pattern_len(barcode)

    print(f"Part one: {total_length}")


def part_two():
    barcode = "".join(input)
    pattern_len = find_pattern_len(barcode)
    print(f"Part two: {pattern_len}")


def main():
    part_one()
    part_two()
