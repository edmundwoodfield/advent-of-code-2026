from pathlib import Path

def parse_input(input_text_path: Path) -> list[str]:
    return input_text_path.read_text().strip().splitlines()