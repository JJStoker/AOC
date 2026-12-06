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
