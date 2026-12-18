from pathlib import Path

from markitdown import MarkItDown


def parse_file(file_path: Path) -> str:
    _md = MarkItDown()
    return _md.convert(file_path).markdown