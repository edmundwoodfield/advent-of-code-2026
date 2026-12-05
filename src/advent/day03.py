from pathlib import Path

import advent.utils


def part_one(input_path: Path) -> int:
    return process_map(input_path, False)


def process_map(input_path: Path, rotate: bool) -> int:
    square_count = 0
    map_lines = advent.utils.parse_input(input_path)
    line_length = len(map_lines[0])
    line_height = len(map_lines)
    for y in range(line_height -1):
        for x in range(line_length - 1):
            if map_lines[y][x] == "#":
                square_count += count_squares(map_lines, x, y, line_length, line_height, rotate)
    return square_count


def count_squares(map_lines: list[str], x: int, y: int, line_length: int, line_height: int, rotate: bool) -> int:
    square_count = 0
    max_height = line_height - y - 1
    max_width = line_length - x - 1
    for vector_index in range(max_height):
        side_length = vector_index + 1
        if (
            side_length <= max_width
            and map_lines[y][x + side_length] == "#"
            and map_lines[y + side_length][x] == "#"
            and map_lines[y + side_length][x + side_length] == "#"
        ):
            square_count += 1
        if rotate and side_length > 1:
            max_rotations = min(x, side_length - 1)
            for rotation_index in range(max_rotations):
                rotation_amount = rotation_index + 1
                point_2 = (x + side_length - rotation_amount, y + rotation_amount)
                point_3 = (x + side_length - (2 * rotation_amount), y + side_length)
                point_4 = (x - rotation_amount, y + side_length - rotation_amount)
                if (
                    point_2[0] < line_length
                    and map_lines[point_2[1]][point_2[0]] == "#"
                    and map_lines[point_3[1]][point_3[0]] == "#"
                    and map_lines[point_4[1]][point_4[0]] == "#"
                ):
                    square_count += 1
    return square_count

def part_two(input_path: Path) -> int:
    return process_map(input_path, True)


def main() -> None:
    path = Path(__file__).parent.parent.parent/"inputs"/"input_03.txt"
    result1 = part_one(path)
    result2 = part_two(path)
    print(f"Result 1: {result1}")
    print(f"Result 2: {result2}")

if __name__ == "__main__":
    main()