from pathlib import Path

import advent.day01


TEST_PATH = Path(__file__).parent/"test_inputs"/"1.txt"


def test_part_one() -> None:
    assert advent.day01.part_one(TEST_PATH) == 186276


def test_part_two() -> None:
    assert advent.day01.part_two(TEST_PATH) == 193050