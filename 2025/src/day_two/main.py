from pathlib import Path
from utils import read_file


def find_repeating_numbers_part_one(lower: int, upper: int):
    repeating_numbers = []
    while lower <= upper:
        string = str(lower)
        lower += 1
        if len(string) % 2 is not 0:
            continue
        left = string[int(len(string) / 2):]
        right = string[:int(len(string) / 2)]
        if(left == right):
            repeating_numbers.append(int(string))
        
    return repeating_numbers



def part_one(ranges: list[str]):
    repeating_numbers = []
    for range in ranges:
        lower, _, upper = range.partition("-")
        repeating_numbers.extend(find_repeating_numbers_part_one(int(lower), int(upper)))
    sum = 0
    for number in repeating_numbers:
        sum += number
    print(f"Part one: The answer is {sum}")

def find_repeating_numbers_part_two(lower: int, upper: int):
    repeating_numbers = []
    while lower <= upper:
        string = str(lower)
        len_string = len(string)
        lower += 1
        
        first = string[0]
        next = string.find(first, 1)
        while next is not -1:
            sub = string[:next]
            len_sub = len(sub)
            test = sub * int(len_string / len_sub)
            if string == test:
                repeating_numbers.append(int(string))
                break
            else:
                next = string.find(first, next + 1)


        
    return repeating_numbers

def part_two(ranges: list[str]):
    repeating_numbers = []
    for range in ranges:
        [lower, upper] = range.split("-")
        repeating_numbers.extend(find_repeating_numbers_part_two(int(lower), int(upper)))
    sum = 0
    for number in repeating_numbers:
        sum += number
    print(f"Part two: The answer is {sum}")

def main():
    for line in read_file(Path(__file__).parent / "input.txt"):
        ranges = line.split(",")
        part_one(ranges)
        part_two(ranges)