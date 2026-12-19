from pathlib import Path
from math import floor


class Keypad:
    def __init__(
            self, 
            has_bksp: bool, 
            has_oct: bool, 
            plain_ints: list[int], 
            star_ints: list[int], 
            slash_ints: list[int], 
            switch_pairs: list[tuple[int, int]]):
        self.has_bksp = has_bksp
        self.has_oct = has_oct
        self.plain_ints = plain_ints
        self.star_ints = star_ints
        self.slash_ints = slash_ints
        self.switch_pairs = switch_pairs

def get_buttons(input_path: Path) -> Keypad:
    has_bksp = False
    has_oct = False
    plain_ints = []
    star_ints = []
    slash_ints = []
    switch_pairs = []
    raw_buttons = input_path.read_text().strip().split(" ")
    for button in raw_buttons:
        if button == "[bksp]":
            has_bksp = True
        elif button == "[oct]":
            has_oct = True
        elif len(button) == 3:
            plain_ints.append(int(button[1]))
        elif button[1] == "*":
            star_ints.append(int(button[2]))
        elif button[1] == "/":
            slash_ints.append(int(button[2]))
        elif button[3] == ">":
            switch_pairs.append((int(button[1]), int(button[4])))
        else: raise ValueError("unexpected button")
    return(Keypad(has_bksp, has_oct, plain_ints, star_ints, slash_ints, switch_pairs))


def all_key_presses(possible_inputs: set[int], keypad: Keypad) -> set[int]:
    possible_outputs = set[int]()
    for possible_input in possible_inputs:
        if keypad.has_oct:
            possible_outputs.add(octify(possible_input))
        if keypad.has_bksp:
            possible_outputs.add(bksp(possible_input))
        for plain in keypad.plain_ints:
            possible_outputs.add(plain_int(possible_input, plain))
        for star in keypad.star_ints:
            possible_outputs.add(star_int(possible_input, star))
        for slash in keypad.slash_ints:
            possible_outputs.add(slash_int(possible_input, slash))
        for switch_from, switch_to in keypad.switch_pairs:
            possible_outputs.add(switch_ints(possible_input, switch_from, switch_to))
    return possible_outputs

def part_one(input_path: Path) -> int:
    keypad = get_buttons(input_path)
    possible_numbers = {0}
    i = 0
    while i < 3:
        possible_numbers = possible_numbers.union(all_key_presses(possible_numbers, keypad))
        i += 1

    return sum(possible_numbers)


def plain_int(input: int, button_int: int) -> int:
    return int(str(input) + str(button_int))


def star_int(input: int, button_int: int) -> int:
    return (input * button_int)


def slash_int(input: int, button_int: int) -> int:
    return floor(int(input)/button_int)


def switch_ints(input: int, from_int: int, to_int: int) -> int:
    return int(str(input).replace(str(from_int), str(to_int)))


def octify(input: int) -> int:
    return int(str(oct(input))[2:])


def bksp(input: int) -> int:
    string_input = str(input)
    if len(string_input) <= 1:
        return 0
    else: return int(string_input[:-1])


def sum_possible_numbers(buttons: list, max_presses: int) -> int:
    possible_numbers = {0}
    return sum(possible_numbers)


def part_two(input_path: Path) -> int:
    return -1


def main() -> None:
    path = Path(__file__).parent.parent.parent/"inputs"/"input_05.txt"
    result1 = part_one(path)
    result2 = part_two(path)
    print(f"Result 1: {result1}")
    print(f"Result 2: {result2}")

if __name__ == "__main__":
    main()