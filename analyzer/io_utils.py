from typing import Generator

def load_lines(file_path: str) -> Generator[str, None, None]:
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                yield line
    except FileNotFoundError:
        raise FileNotFoundError(f'File not found: {file_path}')
