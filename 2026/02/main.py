from typing import Counter

from aoc import lines


PATTERN = 'roygbv'

def part_01(text: str):
    [waypoints] = lines(text, str)
    print (waypoints)
    pos = 'r'
    distance = 0
    for point in waypoints:
        cur_ix = PATTERN.index(pos)
        new_ix = PATTERN.index(point)
        mov = (new_ix - cur_ix) if new_ix > cur_ix else (len(PATTERN) - cur_ix) + new_ix
        distance += mov
        pos = point
    return distance

def part_02(text: str):
    [waypoints] = lines(text, str)

    counted = Counter([ p for p in waypoints ]).most_common()
    sorter = lambda t1: 999 if t1[0] == 'r' else PATTERN.index(t1[0])
    counted_points = "".join([
        p * c
        for p, c in sorted(counted, key=sorter, reverse=True)
    ])
    print (counted_points)
    pos = 'r'
    distance = 0
    for point in counted_points:
        cur_ix = PATTERN.index(pos)
        new_ix = PATTERN.index(point)
        mov = (new_ix - cur_ix) if new_ix > cur_ix else (len(PATTERN) - cur_ix) + new_ix
        distance += mov
        pos = point
    return distance
