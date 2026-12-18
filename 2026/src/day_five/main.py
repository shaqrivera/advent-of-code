from pathlib import Path
from utils import read_file
import re
import itertools
from enum import Enum
from functools import reduce

input = next(read_file(Path(__file__).parent / "input.txt"))

"""
Find the amount of unique numbers that can be reached in three button presses

1. Parse buttons
2. Find all possible 3 button combinations (order-sensitive)
3. Calculate the results of the combinations
4. Sum the unique results

Button types:
single number -> append number to value or replace 0
* -> multiply
/ -> divide and round down
oct -> convert to octal representation
bksp -> remove the rightmost digit or replace with 0 if length is 1
-> replace
"""

class ButtonType(Enum):
    APPEND = 1
    MULTIPLY = 2
    DIVIDE = 3
    OCTAL = 4
    BACKSPACE = 5
    REPLACE = 6

def parse_button_type(button: str):
    if button == "oct":
        return ButtonType.OCTAL
    if button == "bksp":
        return ButtonType.BACKSPACE
    if button.startswith("/"):
        return ButtonType.DIVIDE
    if button.startswith("*"):
        return ButtonType.MULTIPLY
    if button.find("->") != -1:
        return ButtonType.REPLACE
    return ButtonType.APPEND



# def parse_buttons(line: str):
#     b_list = [re.sub(r"[\[\]]", "", b) for b in line.split(" ")]
#     buttons_by_type = {}
#     for b in b_list:
#         type = parse_button_type(b)
#         buttons_by_type.setdefault(type, [])
#         if type == ButtonType.APPEND:
#             buttons_by_type[type].append(b)
#         if type == ButtonType.OCTAL or type == ButtonType.BACKSPACE:
#             buttons_by_type[type].append(None)
#         if type == ButtonType.MULTIPLY or type == ButtonType.DIVIDE:
#             buttons_by_type[type].append(b[1:])
#         if type == ButtonType.REPLACE:
#             buttons_by_type[type].append(b.split("->"))

#     return buttons_by_type


    
def is_possible(combo: list[str], b_list: list[str]):
    copy = b_list.copy()
    for button in combo:
        try:
            copy.remove(button)
        except ValueError:
            return False
    return True

def eval_button(button: str, display: str):
    if button == "oct":
        return str(oct(int('0')))[2:]
    if button == "bksp":
        display_len = len(display)
        return '0' if display_len <= 1 else display[:display_len - 1]
    if button.startswith("/"):
        divide_by = int(button[1:])
        if divide_by == 0:
            raise ValueError(message='What are you trying to do, kill us all?')
        return str(int(int(display) / divide_by))
    if button.startswith("*"):
        multiply_by = int(button[1:])
        return str(int(int(display) * multiply_by))
    if button.find("->") != -1:
        find, replace = button.split('->')
        return display.replace(find, replace)
    if display == '0':
        return button 
    else:
        return display + button



def eval_combo(combo):
    display = '0'
    for button in combo:
        display = eval_button(button, display)
    return int(display)
        
    


def part_one():
    b_list = [re.sub(r"[\[\]]", "", b) for b in input.split(" ")]
    combinations = []
    for i in range(3):
        combinations += itertools.product(b_list, repeat=i + 1) 
    possible_combos = filter(lambda x : is_possible(x, b_list), combinations)
    possible_values = set()
    for combo in possible_combos:
        possible_values.add(eval_combo(combo))
    total = reduce(lambda x, y: x+y, possible_values)
    print(f"Part one: {total}")


def part_two():

    print(f"Part two:")


def main():
    part_one()
    part_two()
