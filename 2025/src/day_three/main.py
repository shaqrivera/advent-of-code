from pathlib import Path
from utils import read_file

def calculate_answer(result_length: int):
    total = 0
    for line in read_file(Path(__file__).parent / "input.txt"):
        highest_number = 9
        result = ""
        search_index = 0
        while highest_number >= 0 and len(result) < result_length:
            end =  len(line) - (result_length - len(result))
            found = line.find(str(highest_number), search_index, end + 1)
            if found == -1:
                highest_number -= 1
                continue
            result += str(highest_number)
            search_index = found + 1
            highest_number = 9
        total += int(result)
    return total

def part_one():
    total = calculate_answer(2)
    print(f"Part one: The answer is {total}")



def part_two():
    total = calculate_answer(12)
    print(f"Part two: The answer is {total}")

def main():
    part_one()
    part_two()