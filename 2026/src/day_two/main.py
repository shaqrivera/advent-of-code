from pathlib import Path
from utils import read_file

input = next(read_file(Path(__file__).parent / "input.txt"))
rainbow = ["r", "o", "y", "g", "b", "v"]


def calc_dist(order: list, current: str, next: str):
    current_index = order.index(current)
    next_index = order.index(next)

    if current_index is next_index:
        return len(order)

    if current_index < next_index:
        return next_index - current_index

    start_dist = next_index + 1
    end_dist = (len(order) - 1) - current_index
    return start_dist + end_dist


def part_one():
    current = "r"
    total_distance = 0

    for step in input:
        total_distance += calc_dist(rainbow, current, step)
        current = step
    print(f"Part one: {total_distance}")


def part_two():
    current = "r"
    total_distance = 0
    candidates = {}
    for step in input:
        candidates[step] = candidates.get(step, 0) + 1

    while len(candidates):
        distances = sorted(
            [(key, calc_dist(rainbow, current, key)) for key in candidates.keys()],
            key=lambda item: item[1],
            reverse=True,
        )
        winner, distance = distances[0]
        total_distance += distance
        current = winner
        candidates[winner] -= 1
        if candidates[winner] <= 0:
            candidates.pop(winner)

    print(f"Part two: {total_distance}")


def main():
    part_one()
    part_two()
