from pathlib import Path
import pytest

import advent.day03


@pytest.mark.parametrize("test_input_path, expected", [
    (Path(__file__).parent / "test_inputs" / "3" /"1.txt", 1),
    (Path(__file__).parent / "test_inputs" / "3" /"2.txt", 2),
    (Path(__file__).parent / "test_inputs" / "3" /"5.txt", 5),
    (Path(__file__).parent / "test_inputs" / "3" /"30.txt", 30),
    ])
def test_part_one(test_input_path: Path, expected: int) -> None:
    assert advent.day03.part_one(test_input_path) == expected

@pytest.mark.parametrize("test_input_path, expected", [
    (Path(__file__).parent / "test_inputs" / "3" /"6.txt", 6),
    (Path(__file__).parent / "test_inputs" / "3" /"196.txt", 196),
    ])
def test_part_two(test_input_path: Path, expected: int) -> None:
    assert advent.day03.part_two(test_input_path) == expected
