from pathlib import PurePosixPath
from typing import TypeVar

from wcmatch import glob

T = TypeVar("T")


def flatten_list(items: list[list[T] | T]) -> list[T]:
    result: list[T] = []
    for item in items:
        if isinstance(item, list):
            result.extend(item)
        else:
            result.append(item)
    return result


def create_absolute_pattern(path: PurePosixPath, pattern: str) -> str:
    # only the pattern is a glob, special characters in directory names are literal
    escaped_path = PurePosixPath(glob.escape(path.as_posix(), unix=True))
    return (escaped_path / pattern).as_posix() + ("/" if pattern.endswith("/") else "")
