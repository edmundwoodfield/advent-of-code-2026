from pathlib import Path

import advent.day04


TEST_PATH = Path(__file__).parent/"test_inputs"/"4.txt"


def test_part_one() -> None:
    assert advent.day04.part_one(TEST_PATH) == 16


# def test_part_two() -> None:
#     assert advent.day04.part_two(input) == expected