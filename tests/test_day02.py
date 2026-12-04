import pytest

import advent.day02


@pytest.mark.parametrize("test_input, expected", [("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)])
def test_part_one(test_input: str, expected: int) -> None:
    assert advent.day02.part_one(test_input) == expected

@pytest.mark.parametrize("test_input, expected", [("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)])
def test_part_two(test_input: str, expected: int) -> None:
    assert advent.day02.part_two(test_input) == expected