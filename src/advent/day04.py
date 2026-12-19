from pathlib import Path

import advent.utils


def part_one(input_path: Path) -> int:
    barcodes = advent.utils.parse_input(input_path)
    return sum(count_minimum_instructions(barcode) for barcode in barcodes)


def count_minimum_instructions(barcode: str) -> int:
    rainbow_indices: dict[str, list[int]] = {}
    for i, character in enumerate(barcode):
        if character != "?":
            rainbow_indices.setdefault(character, []).append(i)
    indices_list = list(rainbow_indices.values())
    if len(indices_list) <= 1:
        return 1
    for i in range(2, len(barcode) + 1):
        used_modulos: set[int] = set()
        for letter_indices in indices_list:
            modulos = {index % i for index in letter_indices}
            if not used_modulos.isdisjoint(modulos):
                break
            used_modulos.update(modulos)
        else:
            return i
    raise Exception("calculation failed")


def part_two(input_path: Path) -> int:
    return count_minimum_instructions(str.join("",advent.utils.parse_input(input_path)))


def main() -> None:
    path = Path(__file__).parent.parent.parent/"inputs"/"input_04.txt"
    result1 = part_one(path)
    result2 = part_two(path)
    print(f"Result 1: {result1}")
    print(f"Result 2: {result2}")

if __name__ == "__main__":
    main()