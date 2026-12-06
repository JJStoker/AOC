### Scaffolding slop
import re
from collections.abc import Callable, Iterator

DIRS4 = [(-1, 0), (0, 1), (1, 0), (0, -1)]
DIRS8 = DIRS4 + [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def lines[T](text: str, cast: Callable[[str], T] = str) -> list[T]:
    return [cast(line) for line in text.splitlines()]


def blocks(text: str) -> list[str]:
    return text.strip().split("\n\n")


def ints(s: str) -> list[int]:
    return [int(n) for n in re.findall(r"-?\d+", s)]


def grid(text: str) -> dict[tuple[int, int], str]:
    return {(r, c): ch for r, row in enumerate(text.splitlines()) for c, ch in enumerate(row)}


def neighbours(pos: tuple[int, int], dirs=DIRS4) -> Iterator[tuple[int, int]]:
    r, c = pos
    return ((r + dr, c + dc) for dr, dc in dirs)
