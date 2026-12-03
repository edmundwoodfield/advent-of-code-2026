from collections import Counter
from pathlib import Path
from math import prod

import advent.utils


def get_counts(input_path: Path) -> Counter[str]:
    return Counter(advent.utils.parse_input(input_path))


def multiply_x_elements(grouped: list[tuple[str, int]], x: int) -> int:
    return prod(int(item) for item, _ in grouped[:x])


def part_one(input_path: Path) -> int:
    return multiply_x_elements(get_counts(input_path).most_common(), 3)


def part_two(input_path: Path) -> int:
    return multiply_x_elements(get_counts(input_path).most_common()[-3:], 3)


def main() -> None:
    path = Path(__file__).parent.parent.parent/"inputs"/"input_1_1.txt"
    result1 = part_one(path)
    result2 = part_two(path)
    print(f"Result 1: {result1}")
    print(f"Result 2: {result2}")

if __name__ == "__main__":
    main()