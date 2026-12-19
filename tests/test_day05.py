from pathlib import Path
import pytest

import advent.day05

TEST_PATH = Path(__file__).parent/"test_inputs"/"5.txt"


def test_part_one() -> None:
    assert advent.day05.part_one(TEST_PATH) == 4268


def test_get_buttons() -> None:
    keypad = advent.day05.get_buttons(TEST_PATH)
    assert keypad.has_bksp == True
    assert keypad.has_oct == True
    assert keypad.plain_ints == [9]
    assert keypad.star_ints == [9]
    assert keypad.slash_ints == [2]
    assert keypad.switch_pairs == [(1,9)]


@pytest.mark.parametrize("test_input, test_int, expected", [(0, 4, 4), (2435, 4, 24354)])
def test_plain_int(test_input: int, test_int: int, expected: int) -> None:
    assert advent.day05.plain_int(test_input, test_int) == expected


@pytest.mark.parametrize("test_input, test_int, expected", [(0, 4, 0), (2435, 4, 9740)])
def test_star_int(test_input: int, test_int: int, expected: int) -> None:
    assert advent.day05.star_int(test_input, test_int) == expected


@pytest.mark.parametrize("test_input, test_int, expected", [(0, 4, 0), (2435, 4, 608)])
def test_slash_int(test_input: int, test_int: int, expected: int) -> None:
    assert advent.day05.slash_int(test_input, test_int) == expected


@pytest.mark.parametrize("test_input, from_int, to_int, expected", [(0, 0, 4, 4), (2435, 4, 7, 2735)])
def test_switch_ints(test_input: int, from_int: int, to_int: int,  expected: int) -> None:
    assert advent.day05.switch_ints(test_input, from_int, to_int) == expected


@pytest.mark.parametrize("test_input, expected", [(0, 0), (123, 173), (173, 255)])
def test_octify(test_input: int, expected: int) -> None:
    assert advent.day05.octify(test_input) == expected


@pytest.mark.parametrize("test_input, expected", [(0, 0), (123, 12), (7, 0)])
def test_bksp(test_input: int, expected: int) -> None:
    assert advent.day05.bksp(test_input) == expected


# def test_part_two() -> None:
#     test_path = Path(__file__).parent/"test_inputs"/"4_2.txt"
#     assert advent.day05.part_two(test_path) == 