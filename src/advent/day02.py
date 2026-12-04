from pathlib import Path

RAINBOW = "roygbv"


def part_one(program: str) -> int:
    total = 0
    current = "r"
    for character in program:
        total += gap_size(current, character)
        current = character
    return total


def gap_size(source: str, destination: str) -> int:
    source_index = RAINBOW.index(source)
    destination_index = RAINBOW.index(destination)
    if source_index < destination_index:
        return destination_index - source_index
    else:
        return destination_index + len(RAINBOW) - source_index

def part_two(program: str) -> int:
    rearranged_rainbow = "rvbgyo"
    list_program = list(program)
    list_program.sort(key= lambda character: rearranged_rainbow.index(character) )
    new_program = "".join(list_program)
    return part_one(new_program)


def main() -> None:
    path = Path(__file__).parent.parent.parent/"inputs"/"input_02.txt"
    program = path.read_text().strip()
    result1 = part_one(program)
    result2 = part_two(program)
    print(f"Result 1: {result1}")
    print(f"Result 2: {result2}")

if __name__ == "__main__":
    main()