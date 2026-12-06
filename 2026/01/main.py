from collections import Counter
from functools import reduce
from itertools import product
from operator import mul

from aoc import lines


def part_01(text: str):
    counter = Counter(lines(text, int)).most_common(3)
    return reduce(mul, [k for k, _ in counter ], 1)

def part_02(text: str):
    counter = Counter(lines(text, int)).most_common()
    counter.reverse()
    return reduce(mul, [k for k, _ in counter[:3]], 1)
