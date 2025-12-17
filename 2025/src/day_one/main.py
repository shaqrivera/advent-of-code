from pathlib import Path
from typing import Tuple
from utils import read_file

class Directions:
    LEFT='L'
    RIGHT='R'

def translate_selected_number(number: int, count: int, direction: type[Directions]) -> Tuple[int, int]:
    seen_zero = 0
    remaining_count = count
    translated_number = number

    while remaining_count:
        remaining_count -= 1
        translated_number = translated_number - 1 if direction == Directions.LEFT else translated_number + 1
        if translated_number == 100:
            translated_number = 0
        if translated_number == -1:
            translated_number = 99
        if translated_number == 0:
            seen_zero += 1
    
    return translated_number, seen_zero


def part_one():
    seen_zero = 0
    selected_number = 50
    for line in read_file(Path(__file__).parent / "input.txt"):
        direction = line[:1]
        count = int(line[1:])

        selected_number, _ = translate_selected_number(selected_number, count, direction)
        
        if selected_number == 0:
            seen_zero += 1

    print(f"Part one: The password is {seen_zero}")
    
def part_two():
    seen_zero = 0
    selected_number = 50
    for line in read_file(Path(__file__).parent / "input.txt"):
        direction = line[:1]
        count = int(line[1:])

        selected_number, rotations = translate_selected_number(selected_number, count, direction)
        seen_zero += rotations

    print(f"Part two: The password is {seen_zero}")

def main():
    part_one()
    part_two()