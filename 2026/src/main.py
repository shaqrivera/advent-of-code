import argparse

from day_one import main as day_one
from day_two import main as day_two
from day_three import main as day_three
from day_four import main as day_four
from day_five import main as day_five

days = {1: day_one, 2: day_two, 3: day_three, 4: day_four, 5: day_five}


def main():
    parser = argparse.ArgumentParser(
        description="Select which day to run, or pass nothing to run them all"
    )
    parser.add_argument("-d", "--day", type=int, required=False, help="Day to run")
    args = parser.parse_args()

    method = days.get(args.day) if args.day else None
    if method:
        method()
    else:
        for method in days.values():
            method()


if __name__ == "__main__":
    main()
