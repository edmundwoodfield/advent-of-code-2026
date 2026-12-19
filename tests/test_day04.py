from pathlib import Path

import advent.day04





def test_part_one() -> None:
    test_path = Path(__file__).parent/"test_inputs"/"4_1.txt"
    assert advent.day04.part_one(test_path) == 16


def test_part_two() -> None:
    test_path = Path(__file__).parent/"test_inputs"/"4_2.txt"
    assert advent.day04.part_two(test_path) == 16