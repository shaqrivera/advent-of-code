from pathlib import Path
from utils import read_file

input = list(read_file(Path(__file__).parent / "input.txt"))
TREE = "#"

trees = [
    (x, y)
    for y, line in enumerate(input)
    for x, candidate in enumerate(line)
    if candidate == TREE
]
trees_set = set(trees)


def translate_coords(coords: tuple[int, int], parallel_coords: tuple[int, int]):
    x_dist = parallel_coords[0] - coords[0]
    y_dist = parallel_coords[1] - coords[1]
    return (
        (coords[0] - y_dist, coords[1] + x_dist),
        (parallel_coords[0] - y_dist, parallel_coords[1] + x_dist),
    )


def check_verticals(
    tree_coords: tuple[int, int],
    parallel_tree_coords: tuple[int, int],
    trees: set[tuple[int, int]],
):
    translated_tree_coords, translated_parallel_tree_coords = translate_coords(
        tree_coords, parallel_tree_coords
    )
    return translated_tree_coords in trees and translated_parallel_tree_coords in trees


def part_one():
    squares = 0
    for i, coord in enumerate(trees):
        candidates = filter(
            lambda can: can[0] > coord[0] and can[1] == coord[1], trees[i + 1 :]
        )
        for candidate in candidates:
            if check_verticals(coord, candidate, trees_set):
                squares += 1

    print(f"Part one: {squares}")


def part_two():
    squares = 0
    for i, coord in enumerate(trees):
        candidates = filter(lambda can: can[0] > coord[0], trees[i + 1 :])
        for candidate in candidates:
            if check_verticals(coord, candidate, trees_set):
                squares += 1

    print(f"Part two: {squares}")


def main():
    part_one()
    part_two()
